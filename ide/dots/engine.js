// Motore dei Dots: agenti persistenti e proattivi che girano in locale via Ollama.
//
// Ogni dot ha un incarico, una memoria, un piano di task, una chat, un registro
// attività e una politica di permessi. Il motore lo risveglia secondo la sua
// pianificazione, quando cambiano file del laboratorio, all'avvio o quando
// l'utente gli scrive; le azioni sensibili passano da una coda di approvazioni.
'use strict';

const { EventEmitter } = require('events');
const { BrowserWindow, Notification } = require('electron');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const T = require('./tools');

const uid = () => crypto.randomBytes(5).toString('hex');
const now = () => Date.now();
const slug = s => (String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'dot');

const NOTHING = 'NIENTE_DA_FARE';
const APPROVAL_TIMEOUT_MS = 30 * 60 * 1000;

function newDot(p = {}) {
  return {
    id: uid(),
    name: p.name || 'Nuovo dot',
    emoji: p.emoji || '●',
    model: p.model || '',
    mission: p.mission || '',
    // Con i modelli «thinking» (qwen3) il ragionamento separato tiene pulite le risposte.
    think: true,
    schedule: { enabled: false, everyMin: 60, ...(p.schedule || {}) },
    triggers: { onStart: false, onFileChange: false, filePattern: '', ...(p.triggers || {}) },
    limits: { maxSteps: 15, maxRunsPerDay: 48 },
    permissions: { ...T.DEFAULT_PERMS, ...(p.permissions || {}) },
    paused: false,
    memory: [], preferences: [], tasks: [], chat: [], log: [], artifacts: [],
    stats: { runs: 0, lastRun: 0, nextRun: 0, day: '', runsToday: 0 },
    created: now(),
  };
}

class DotBrowser {
  constructor(engine, dot) { this.engine = engine; this.dot = dot; this.win = null; }
  ensure() {
    if (this.win && !this.win.isDestroyed()) return this.win;
    this.win = new BrowserWindow({
      width: 1200, height: 850, show: false, title: `Browser di ${this.dot.name}`,
      webPreferences: { partition: 'persist:dots', sandbox: true, contextIsolation: true, nodeIntegration: false },
    });
    this.win.setMenu(null);
    this.win.on('close', e => { if (!this.engine.quitting) { e.preventDefault(); this.win.hide(); } });
    this.win.webContents.setWindowOpenHandler(({ url }) => { this.win.loadURL(url); return { action: 'deny' }; });
    return this.win;
  }
  async open(url) {
    if (!/^https?:\/\//i.test(url)) return 'URL non valido';
    const w = this.ensure();
    try { await w.loadURL(url); } catch (e) { /* redirect/abort: si legge comunque */ }
    await new Promise(r => setTimeout(r, 800));
    return this.read();
  }
  async read() {
    const w = this.ensure();
    const r = await w.webContents.executeJavaScript(`(() => {
      const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
      const els = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),textarea,select,[role=button],[role=link],[contenteditable=true]')].filter(vis).slice(0, 150);
      document.querySelectorAll('[data-dot-idx]').forEach(e => e.removeAttribute('data-dot-idx'));
      const lines = els.map((e, i) => {
        e.setAttribute('data-dot-idx', i);
        const t = e.tagName.toLowerCase();
        const label = (e.innerText || e.value || e.getAttribute('aria-label') || e.placeholder || e.name || e.title || '').trim().replace(/\\s+/g, ' ').slice(0, 80);
        const type = e.type ? ' type=' + e.type : '';
        const href = t === 'a' ? ' -> ' + (e.getAttribute('href') || '').slice(0, 90) : '';
        return '[' + i + '] <' + t + type + '> ' + label + href;
      });
      return { title: document.title, url: location.href, text: (document.body ? document.body.innerText : '').slice(0, 7000), els: lines.join('\\n') };
    })()`);
    return `Pagina: ${r.title}\nURL: ${r.url}\n\n--- Testo ---\n${r.text}\n\n--- Elementi interattivi ---\n${r.els || '(nessuno)'}`;
  }
  async act(index, js) {
    const w = this.ensure();
    const ok = await w.webContents.executeJavaScript(`(() => { const e = document.querySelector('[data-dot-idx="${Number(index)}"]'); if (!e) return false; e.scrollIntoView({block:'center'}); ${js}; return true; })()`);
    if (!ok) return `Elemento [${index}] non trovato: rileggi la pagina con browser_read.`;
    await new Promise(r => setTimeout(r, 1500));
    return this.read();
  }
  click(i) { return this.act(i, 'e.click()'); }
  fill(i, v) {
    return this.act(i, `const v = ${JSON.stringify(String(v))}; e.focus();
      if (e.isContentEditable) e.innerText = v; else {
        const proto = e.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : e.tagName === 'SELECT' ? HTMLSelectElement.prototype : HTMLInputElement.prototype;
        Object.getOwnPropertyDescriptor(proto, 'value').set.call(e, v); }
      e.dispatchEvent(new Event('input', {bubbles:true})); e.dispatchEvent(new Event('change', {bubbles:true}))`);
  }
  submit(i) { return this.act(i, `if (e.form) { e.form.requestSubmit ? e.form.requestSubmit() : e.form.submit(); } else { e.dispatchEvent(new KeyboardEvent('keydown', {key:'Enter', code:'Enter', keyCode:13, bubbles:true})); }`); }
  show(v) { const w = this.ensure(); v ? w.show() : w.hide(); return w.isVisible(); }
  destroy() { if (this.win && !this.win.isDestroyed()) this.win.destroy(); }
}

class DotsEngine extends EventEmitter {
  constructor({ dataDir, getSettings, focusApp, secrets }) {
    super();
    this.dataDir = dataDir;
    this.getSettings = getSettings;
    this.focusApp = focusApp;
    this.secrets = secrets;       // { get(name), set(name, value) } cifrati con safeStorage
    this.dots = new Map();
    this.rt = new Map();          // stato di esecuzione non persistito
    this.approvals = new Map();   // id -> { id, dotId, cap, tool, title, detail, ts, resolve }
    this.browsers = new Map();
    this.capsCache = new Map();
    this.saveTimers = new Map();
    this.quitting = false;
    fs.mkdirSync(dataDir, { recursive: true });
    for (const f of fs.readdirSync(dataDir)) {
      if (!f.endsWith('.json')) continue;
      try {
        const d = JSON.parse(fs.readFileSync(path.join(dataDir, f), 'utf8'));
        const base = newDot();
        this.dots.set(d.id, { ...base, ...d, permissions: { ...base.permissions, ...d.permissions }, stats: { ...base.stats, ...d.stats }, limits: { ...base.limits, ...d.limits } });
      } catch (e) { console.error('dot non leggibile', f, e.message); }
    }
  }

  // ------------------------------------------------------------ avvio/arresto
  start() {
    for (const d of this.dots.values()) {
      if (d.schedule.enabled && !d.stats.nextRun) d.stats.nextRun = now() + d.schedule.everyMin * 60000;
      if (d.triggers.onStart && !d.paused) setTimeout(() => this.run(d.id, 'avvio di Lab Studio'), 4000);
    }
    this.timer = setInterval(() => this.tick(), 20000);
    this.watchWorkspace();
  }
  stopAll() {
    this.quitting = true;
    clearInterval(this.timer);
    try { this.watcher?.close(); } catch {}
    for (const id of this.rt.keys()) this.stop(id);
    for (const b of this.browsers.values()) b.destroy();
    for (const d of this.dots.values()) this.saveNow(d);
  }

  tick() {
    const t = now();
    for (const d of this.dots.values()) {
      if (d.paused || !d.schedule.enabled || this.isRunning(d.id)) continue;
      if (!d.stats.nextRun) d.stats.nextRun = t + d.schedule.everyMin * 60000;
      if (t >= d.stats.nextRun) this.run(d.id, `ciclo pianificato (ogni ${d.schedule.everyMin} min)`);
    }
  }

  watchWorkspace() {
    const root = this.getSettings().workspace;
    try { this.watcher?.close(); } catch {}
    this.pendingFiles = new Set();
    try {
      this.watcher = fs.watch(root, { recursive: true }, (_ev, f) => {
        if (!f || /(^|[\\/])(\.git|node_modules|__pycache__|dots_output)([\\/]|$)/.test(f)) return;
        if (this.selfWrites?.has(path.join(root, f))) return;
        this.pendingFiles.add(f);
        clearTimeout(this.fileTimer);
        this.fileTimer = setTimeout(() => this.flushFileChanges(), 15000);
      });
    } catch (e) { console.warn('watch non disponibile:', e.message); }
  }
  flushFileChanges() {
    const changed = [...this.pendingFiles]; this.pendingFiles.clear();
    if (!changed.length) return;
    for (const d of this.dots.values()) {
      if (d.paused || !d.triggers.onFileChange) continue;
      const pats = d.triggers.filePattern.split(/[,;]/).map(s => s.trim().toLowerCase()).filter(Boolean);
      const hit = changed.filter(f => !pats.length || pats.some(p => f.toLowerCase().includes(p)));
      if (hit.length) this.run(d.id, 'file modificati: ' + hit.slice(0, 15).join(', '));
    }
  }
  fileChanged(abs) {
    this.selfWrites = this.selfWrites || new Set();
    this.selfWrites.add(abs); setTimeout(() => this.selfWrites.delete(abs), 20000);
    this.emit('fs', abs);
  }

  // ---------------------------------------------------------- persistenza/UI
  save(d) {
    clearTimeout(this.saveTimers.get(d.id));
    this.saveTimers.set(d.id, setTimeout(() => this.saveNow(d), 400));
    this.emit('changed', d.id);
  }
  saveNow(d) {
    if (!this.dots.has(d.id)) return;
    fs.writeFileSync(path.join(this.dataDir, d.id + '.json'), JSON.stringify(d, null, 1));
  }
  summary(d) {
    const r = this.rt.get(d.id);
    return {
      id: d.id, name: d.name, emoji: d.emoji, model: d.model, paused: d.paused,
      status: d.paused ? 'in pausa' : r?.waiting ? 'attende approvazione' : r ? 'al lavoro' : 'inattivo',
      running: !!r, nextRun: d.schedule.enabled ? d.stats.nextRun : 0,
      openTasks: d.tasks.filter(t => t.status !== 'done').length,
      unread: d.unread || 0,
    };
  }
  list() { return [...this.dots.values()].sort((a, b) => a.created - b.created).map(d => this.summary(d)); }
  get(id) { const d = this.dots.get(id); return d && { ...d, rt: this.summary(d), artifactDir: this.artifactDir(d) }; }
  log(d, type, text) {
    d.log.push({ ts: now(), type, text: String(text).slice(0, 4000) });
    if (d.log.length > 600) d.log.splice(0, d.log.length - 600);
    this.save(d);
  }
  say(d, role, content, extra = {}) {
    const m = { id: uid(), ts: now(), role, content, ...extra };
    d.chat.push(m);
    if (d.chat.length > 600) d.chat.splice(0, d.chat.length - 600);
    if (role !== 'user') d.unread = (d.unread || 0) + 1;
    this.save(d);
    return m;
  }
  markRead(id) { const d = this.dots.get(id); if (d && d.unread) { d.unread = 0; this.save(d); } }

  create(p) {
    const d = newDot({ model: this.getSettings().model, ...p });
    this.dots.set(d.id, d);
    this.say(d, 'assistant', `Ciao, sono **${d.name}**. ${d.mission ? 'Il mio incarico: ' + d.mission : 'Scrivimi qui il mio incarico, oppure impostalo in ⚙ Config.'}`);
    this.saveNow(d);
    return d.id;
  }
  update(id, patch) {
    const d = this.dots.get(id); if (!d) return;
    const allowed = ['name', 'emoji', 'model', 'mission', 'think', 'schedule', 'triggers', 'permissions', 'limits'];
    for (const k of allowed) if (k in patch) d[k] = typeof patch[k] === 'object' && !Array.isArray(patch[k]) ? { ...d[k], ...patch[k] } : patch[k];
    d.schedule.everyMin = Math.max(1, Number(d.schedule.everyMin) || 60);
    if (d.schedule.enabled) d.stats.nextRun = now() + d.schedule.everyMin * 60000;
    this.log(d, 'config', 'Configurazione aggiornata');
  }
  remove(id) {
    this.stop(id);
    this.browsers.get(id)?.destroy(); this.browsers.delete(id);
    this.dots.delete(id);
    try { fs.unlinkSync(path.join(this.dataDir, id + '.json')); } catch {}
    this.emit('changed', id);
  }
  setPaused(id, v) {
    const d = this.dots.get(id); if (!d) return;
    d.paused = !!v; if (v) this.stop(id);
    this.log(d, 'control', v ? 'Messo in pausa dall\'utente' : 'Ripreso dall\'utente');
  }

  // -------------------------------------------------- memoria, task, feedback
  remember(d, text, source = 'utente') {
    const m = { id: uid(), text: String(text).slice(0, 1000), ts: now(), source };
    d.memory.push(m); this.log(d, 'memory', '+ ' + m.text); return `Ricordato (id ${m.id}).`;
  }
  forget(d, id) {
    const n = d.memory.length; d.memory = d.memory.filter(m => m.id !== id);
    this.save(d); return n === d.memory.length ? 'Id non trovato.' : 'Dimenticato.';
  }
  feedback(id, msgId, good, note) {
    const d = this.dots.get(id); if (!d) return;
    const m = d.chat.find(x => x.id === msgId); if (m) m.feedback = good ? 'up' : 'down';
    const snippet = (m?.content || '').replace(/\s+/g, ' ').slice(0, 160);
    const text = `${good ? 'Gradito' : 'Non gradito'}: «${snippet}»${note ? ' — commento: ' + note : ''}`;
    d.preferences.push({ id: uid(), ts: now(), good: !!good, text });
    if (d.preferences.length > 60) d.preferences.splice(0, d.preferences.length - 60);
    this.log(d, 'feedback', text);
  }
  removePref(id, prefId) { const d = this.dots.get(id); if (!d) return; d.preferences = d.preferences.filter(p => p.id !== prefId); this.save(d); }
  taskAdd(d, { title, parent, notes }) {
    const t = { id: uid(), title: String(title).slice(0, 300), status: 'todo', parent: parent || null, notes: notes || '', ts: now() };
    d.tasks.push(t); this.log(d, 'task', '+ ' + t.title); return `Task creato (id ${t.id}).`;
  }
  taskUpdate(d, { id, status, title, notes }) {
    const t = d.tasks.find(x => x.id === id); if (!t) return 'Task non trovato.';
    if (status && ['todo', 'doing', 'done', 'blocked'].includes(status)) t.status = status;
    if (title) t.title = title; if (notes != null) t.notes = notes;
    t.updated = now(); this.log(d, 'task', `${t.title} → ${t.status}`); return 'Aggiornato.';
  }
  taskRemove(id, taskId) { const d = this.dots.get(id); if (!d) return; d.tasks = d.tasks.filter(t => t.id !== taskId && t.parent !== taskId); this.save(d); }
  taskText(d) {
    if (!d.tasks.length) return '(nessun task)';
    const lines = [];
    const add = (parent, depth) => d.tasks.filter(t => (t.parent || null) === parent).forEach(t => {
      lines.push(`${'  '.repeat(depth)}- [${t.status}] ${t.title} (id ${t.id})${t.notes ? ' — ' + t.notes.slice(0, 200) : ''}`);
      add(t.id, depth + 1);
    });
    add(null, 0);
    return lines.join('\n');
  }
  artifactDir(d) { return path.join(this.getSettings().workspace, 'dots_output', slug(d.name)); }
  addArtifact(d, abs) { if (!d.artifacts.includes(abs)) d.artifacts.push(abs); this.save(d); }
  notify(d, title, message) {
    this.say(d, 'notify', `**${title}**\n\n${message}`);
    try {
      const n = new Notification({ title: `${d.emoji} ${d.name}: ${title}`, body: String(message).slice(0, 250) });
      n.on('click', () => this.focusApp(d.id)); n.show();
    } catch {}
    return 'Notifica inviata.';
  }
  scheduleNext(d, minutes) {
    const m = Math.min(10080, Math.max(1, Number(minutes) || 60));
    d.schedule.enabled = true; d.stats.nextRun = now() + m * 60000; this.save(d);
    return `Prossimo risveglio fra ${m} minuti.`;
  }
  browser(d) { if (!this.browsers.has(d.id)) this.browsers.set(d.id, new DotBrowser(this, d)); return this.browsers.get(d.id); }
  showBrowser(id, v) { const d = this.dots.get(id); return d ? this.browser(d).show(v) : false; }
  githubToken() { return this.secrets.get('github'); }

  // ------------------------------------------------------------ approvazioni
  listApprovals() {
    return [...this.approvals.values()].map(({ resolve, ...a }) => ({ ...a, dot: this.dots.get(a.dotId)?.name, emoji: this.dots.get(a.dotId)?.emoji }));
  }
  decide(apId, ok, always) {
    const a = this.approvals.get(apId); if (!a) return;
    this.approvals.delete(apId);
    const d = this.dots.get(a.dotId);
    if (d && always && ok) { d.permissions[a.cap] = 'allow'; this.log(d, 'control', `Permesso «${T.CAPS[a.cap]}» impostato a: consenti sempre`); }
    a.resolve(!!ok);
    this.emit('approvals');
  }
  async approve(d, cap, tool, args) {
    const policy = d.permissions[cap] || 'ask';
    if (policy === 'allow') return true;
    if (policy === 'deny') return false;
    const { title, detail } = T.describe(tool, args);
    const id = uid();
    const r = this.rt.get(d.id); if (r) r.waiting = true;
    this.log(d, 'approval', 'Richiesta approvazione: ' + title);
    const p = new Promise(resolve => {
      this.approvals.set(id, { id, dotId: d.id, cap, capLabel: T.CAPS[cap], tool, title, detail, ts: now(), resolve });
      setTimeout(() => { if (this.approvals.has(id)) this.decide(id, false); }, APPROVAL_TIMEOUT_MS).unref?.();
    });
    this.emit('approvals');
    try {
      const n = new Notification({ title: `${d.emoji} ${d.name} chiede il permesso`, body: title });
      n.on('click', () => this.focusApp(d.id)); n.show();
    } catch {}
    const ok = await p;
    if (r) r.waiting = false;
    this.log(d, 'approval', (ok ? 'Approvato: ' : 'Negato: ') + title);
    return ok;
  }

  // ---------------------------------------------------------------- esecuzione
  isRunning(id) { return this.rt.has(id); }
  stop(id) {
    const r = this.rt.get(id); if (!r) return;
    r.stopped = true; r.again = false; r.ctrl.abort(); r.onAbort.forEach(f => { try { f(); } catch {} });
    for (const a of this.approvals.values()) if (a.dotId === id) this.decide(a.id, false);
    const d = this.dots.get(id); if (d) this.log(d, 'control', 'Fermato dall\'utente');
  }
  send(id, text) {
    const d = this.dots.get(id); if (!d) return;
    this.say(d, 'user', text);
    d.unread = 0;
    this.run(id, 'messaggio dell\'utente');
  }
  async caps(model) {
    if (this.capsCache.has(model)) return this.capsCache.get(model);
    let c = [];
    try { const r = await fetch(this.getSettings().ollamaUrl + '/api/show', { method: 'POST', body: JSON.stringify({ model }) }); c = (await r.json()).capabilities || []; } catch {}
    this.capsCache.set(model, c); return c;
  }

  systemPrompt(d, reason) {
    const root = this.getSettings().workspace;
    return [
      `Sei «${d.name}», un Dot: un agente AI persistente e proattivo che gira in locale (Ollama) dentro Lab Studio, l'ambiente di lavoro del laboratorio digitale genAI_lab_brain.`,
      `INCARICO PERMANENTE:\n${d.mission || '(non ancora definito: chiedi all\'utente quale incarico vuole affidarti)'}`,
      `Data e ora: ${new Date().toLocaleString('it-IT')}. Motivo del risveglio: ${reason}.`,
      `Radice del laboratorio: ${root}. I tuoi artefatti vanno in: ${path.relative(root, this.artifactDir(d))}`,
      `MEMORIA (fatti salvati, usa forget(id) per rimuovere quelli superati):\n${d.memory.map(m => `- [${m.id}] ${m.text}`).join('\n') || '(vuota)'}`,
      `PREFERENZE DELL'UTENTE apprese dal feedback:\n${d.preferences.slice(-20).map(p => '- ' + p.text).join('\n') || '(nessuna)'}`,
      `PIANO (task):\n${this.taskText(d)}`,
      `REGOLE:
- Lavora a piccoli passi concreti e usa gli strumenti invece di indovinare; leggi i file prima di parlarne.
- Tieni aggiornato il piano: scomponi incarichi grandi in task e sotto-task (task_add con parent), segna doing/done/blocked.
- Salva in memoria (remember) solo informazioni durature utili nei cicli futuri (preferenze, decisioni, fatti chiave).
- Produci documenti, analisi e presentazioni come artefatti con save_artifact (presentazioni: un file HTML autonomo con una <section> per slide).
- Usa notify solo per risultati importanti, domande all'utente o problemi, non per ogni passo.
- Alcune azioni richiedono l'approvazione dell'utente: se viene negata non ripeterla, proponi un'alternativa.
- Nei cicli proattivi, se non c'è nulla di utile da fare adesso, rispondi esattamente ${NOTHING} (puoi prima usare schedule_next).
- Rispondi in italiano, in modo conciso; alla fine di un ciclo riassumi cosa hai fatto.`,
    ].join('\n\n');
  }

  history(d) {
    return d.chat.slice(-30).filter(m => m.role !== 'system').map(m => ({
      role: m.role === 'user' ? 'user' : 'assistant',
      content: m.role === 'notify' ? '[notifica inviata all\'utente] ' + m.content : m.content,
    }));
  }

  async run(id, reason) {
    const d = this.dots.get(id); if (!d || d.paused) return;
    if (this.rt.has(id)) { this.rt.get(id).again = reason; return; }
    const today = new Date().toISOString().slice(0, 10);
    if (d.stats.day !== today) { d.stats.day = today; d.stats.runsToday = 0; }
    const userTriggered = reason.startsWith('messaggio');
    if (!userTriggered && d.stats.runsToday >= d.limits.maxRunsPerDay) { this.log(d, 'limit', 'Limite giornaliero di cicli raggiunto: ' + reason); return; }

    const r = { ctrl: new AbortController(), onAbort: [], again: false, stopped: false, waiting: false };
    this.rt.set(id, r);
    d.stats.runs++; d.stats.runsToday++; d.stats.lastRun = now();
    if (d.schedule.enabled) d.stats.nextRun = now() + d.schedule.everyMin * 60000;
    this.log(d, 'run', '▶ Avvio ciclo: ' + reason);
    try { await this.cycle(d, r, reason, userTriggered); }
    catch (e) { if (!r.stopped) { this.log(d, 'error', e.message); this.say(d, 'error', 'Errore: ' + e.message); } }
    finally {
      this.rt.delete(id);
      this.log(d, 'run', '■ Fine ciclo');
      const again = r.again; if (again && !r.stopped) setTimeout(() => this.run(id, again), 500);
    }
  }

  async cycle(d, r, reason, userTriggered) {
    const st = this.getSettings();
    const model = d.model || st.model;
    if (!model) throw new Error('Nessun modello selezionato per questo dot');
    const caps = await this.caps(model);
    const useTools = caps.includes('tools');
    const tools = useTools ? Object.entries(T.DEFS).filter(([, [, cap]]) => !cap || d.permissions[cap] !== 'deny').map(([, [def]]) => def) : undefined;
    const impl = T.makeImpl({ root: st.workspace, dot: d, engine: this, onAbort: f => r.onAbort.push(f) });

    const msgs = [{ role: 'system', content: this.systemPrompt(d, reason) }, ...this.history(d)];
    if (!userTriggered) msgs.push({ role: 'user', content: `[CICLO PROATTIVO — ${reason}] Nessuno ti ha scritto: valuta incarico, piano e contesto, anticipa ciò che servirà e fai il prossimo passo utile. Se non c'è nulla da fare rispondi ${NOTHING}.` });

    for (let step = 0; step < d.limits.maxSteps; step++) {
      if (r.stopped) return;
      const body = { model, messages: msgs, stream: false, options: { temperature: 0.3, num_ctx: st.numCtx || 8192 } };
      if (tools) body.tools = tools;
      if (caps.includes('thinking')) body.think = !!d.think;
      const res = await fetch(st.ollamaUrl + '/api/chat', { method: 'POST', body: JSON.stringify(body), signal: r.ctrl.signal });
      if (!res.ok) throw new Error('Ollama ' + res.status + ': ' + (await res.text()).slice(0, 300));
      const j = await res.json();
      const m = j.message || {};
      // Alcuni modelli mettono il ragionamento nel testo tra <think>…</think>.
      if (m.content && /<think>/i.test(m.content)) {
        const t = m.content.match(/<think>([\s\S]*?)(<\/think>|$)/i);
        m.thinking = (m.thinking || '') + (t ? t[1] : '');
        m.content = m.content.replace(/<think>[\s\S]*?(<\/think>|$)/gi, '').trim();
      }
      const calls = m.tool_calls || [];
      if (m.thinking) this.log(d, 'think', m.thinking);
      msgs.push({ role: 'assistant', content: m.content || '', ...(calls.length ? { tool_calls: calls } : {}) });

      if (!calls.length) {
        const text = (m.content || '').trim();
        if (!text || (!userTriggered && text.includes(NOTHING))) { this.log(d, 'idle', 'Niente da fare in questo ciclo'); return; }
        this.say(d, 'assistant', text, { reason, tokens: j.eval_count });
        return;
      }
      if (m.content?.trim()) this.log(d, 'say', m.content.trim());
      for (const c of calls) {
        if (r.stopped) return;
        const name = c.function?.name; let args = c.function?.arguments || {};
        if (typeof args === 'string') { try { args = JSON.parse(args); } catch { args = {}; } }
        const def = T.DEFS[name];
        let out;
        if (!def) out = 'Strumento sconosciuto: ' + name;
        else {
          const cap = def[1];
          this.log(d, 'tool', `${name} ${JSON.stringify(name === 'write_file' || name === 'save_artifact' ? { ...args, content: `(${String(args.content || '').length} caratteri)` } : args).slice(0, 400)}`);
          const ok = !cap || await this.approve(d, cap, name, args);
          if (r.stopped) return;
          if (!ok) out = 'Azione NON consentita dall\'utente (permesso negato). Non riprovarla.';
          else { try { out = String(await impl[name](args)); } catch (e) { out = 'Errore: ' + e.message; } }
        }
        this.log(d, 'result', `${name} → ${out.slice(0, 600)}`);
        msgs.push({ role: 'tool', tool_name: name, content: out.slice(0, 20000) });
      }
    }
    this.say(d, 'assistant', `Ho raggiunto il limite di ${d.limits.maxSteps} passi per ciclo; riprendo al prossimo risveglio.`, { reason });
  }
}

module.exports = { DotsEngine, CAPS: T.CAPS };
