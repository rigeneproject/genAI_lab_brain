/* Lab Studio — pannello Dots (agenti persistenti e proattivi). Usa gli helper globali di app.js. */
'use strict';

const D = { list: [], current: null, dot: null, tab: 'chat', caps: {}, models: [] };
const fmtTime = ts => ts ? new Date(ts).toLocaleString('it-IT', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '—';
const POLICY = { allow: 'Consenti', ask: 'Chiedi', deny: 'Nega' };
const STATUS_ICON = { todo: '○', doing: '◐', done: '●', blocked: '⛔' };
const NEXT_STATUS = { todo: 'doing', doing: 'done', done: 'todo', blocked: 'todo' };

(async function initDots() {
  D.caps = await lab.dots.caps();
  document.querySelectorAll('.rtab').forEach(t => t.onclick = () => showRightPane(t.dataset.pane));
  document.querySelectorAll('.dtab').forEach(t => t.onclick = () => { D.tab = t.dataset.tab; renderDot(); });
  $('#btn-new-dot').onclick = createDot;
  $('#btn-dots-conn').onclick = toggleConnections;
  $('#dot-send').onclick = sendToDot;
  $('#dot-input').addEventListener('keydown', e => { if (e.key === 'Enter' && e.ctrlKey) { e.preventDefault(); sendToDot(); } });
  $('#dot-run').onclick = () => D.current && lab.dots.run(D.current);
  $('#dot-stop').onclick = () => D.current && lab.dots.stop(D.current);
  $('#dot-pause').onclick = () => D.dot && lab.dots.pause(D.current, !D.dot.paused);
  $('#dot-browser').onclick = async () => { if (D.current) D.browserShown = await lab.dots.browser(D.current, !D.browserShown); };
  $('#dot-folder').onclick = () => D.dot && lab.dots.open(D.dot.artifactDir).then(e => e && toast('Nessun artefatto ancora'));

  lab.dots.onChanged(async id => {
    if (id === D.current && !$('#pane-dots').hidden && document.hasFocus() && D.list.find(x => x.id === id)?.unread !== 0) lab.dots.read(id);
    await refreshList(); if (id === D.current) await loadDot();
  });
  lab.dots.onApprovals(renderApprovals);
  lab.dots.onFocus(id => { showRightPane('pane-dots'); selectDot(id); });
  await refreshList();
  renderApprovals(await lab.dots.approvals());
  if (D.list[0]) selectDot(D.list[0].id);
  setInterval(() => D.dot && D.tab === 'config' ? null : refreshList(), 30000);
})();

function showRightPane(id) {
  document.querySelectorAll('.rtab').forEach(t => t.classList.toggle('active', t.dataset.pane === id));
  document.querySelectorAll('.rpane').forEach(p => (p.hidden = p.id !== id));
  if (id === 'pane-dots' && D.current) lab.dots.read(D.current);
}

async function refreshList() {
  D.list = await lab.dots.list();
  const box = $('#dots-list'); box.innerHTML = '';
  for (const d of D.list) {
    const b = el('div', 'dotpill' + (d.id === D.current ? ' active' : '') + (d.running ? ' running' : '') + (d.paused ? ' paused' : ''));
    b.title = `${d.name} — ${d.status}${d.nextRun ? '\nprossimo risveglio: ' + fmtTime(d.nextRun) : ''}`;
    b.append(el('span', 'em', d.emoji), el('span', 'nm', d.name));
    if (d.unread && d.id !== D.current) b.append(el('span', 'badge', String(d.unread)));
    b.onclick = () => selectDot(d.id);
    box.append(b);
  }
  const unread = D.list.reduce((a, d) => a + (d.unread || 0), 0);
  const badge = $('#dots-badge'); badge.hidden = !unread && !D.approvals?.length;
  badge.textContent = D.approvals?.length ? '!' : unread;
}

async function selectDot(id) {
  D.current = id; D.browserShown = false;
  await loadDot(); refreshList();
  if (!$('#pane-dots').hidden) lab.dots.read(id);
}
async function loadDot() {
  if (!D.current) return;
  D.dot = await lab.dots.get(D.current);
  if (!D.dot) { D.current = null; }
  renderDot();
}

async function createDot() {
  const name = await askText('Nome del nuovo dot (es. «Revisore del lab», «Ricercatore»)');
  if (!name) return;
  const id = await lab.dots.create({ name, emoji: '●' });
  await refreshList(); await selectDot(id);
  D.tab = 'config'; renderDot();
}

async function sendToDot() {
  const t = $('#dot-input').value.trim(); if (!t || !D.current) return;
  $('#dot-input').value = '';
  if (D.tab !== 'chat') D.tab = 'chat';
  await lab.dots.send(D.current, t);
}

// ------------------------------------------------------------- dettaglio dot
function renderDot() {
  const d = D.dot;
  $('#dot-empty').hidden = !!d; $('#dot-detail').hidden = !d;
  if (!d) return;
  $('#dot-title').textContent = `${d.emoji} ${d.name}`;
  const st = $('#dot-status'); st.textContent = d.rt.status; st.className = 'st-' + (d.paused ? 'paused' : d.rt.running ? 'run' : 'idle');
  $('#dot-pause').textContent = d.paused ? '⏵' : '⏸';
  $('#dot-pause').title = d.paused ? 'Riprendi' : 'Metti in pausa';
  document.querySelectorAll('.dtab').forEach(t => t.classList.toggle('active', t.dataset.tab === D.tab));
  $('#dot-composer').hidden = D.tab !== 'chat';
  const body = $('#dot-body');
  const keepBottom = body.scrollHeight - body.scrollTop - body.clientHeight < 80 || D.lastTab !== D.tab;
  const scrollTop = body.scrollTop;
  if (D.tab === 'config' && D.lastTab === 'config' && body.contains(document.activeElement)) return; // non perdere ciò che si sta scrivendo
  body.innerHTML = '';
  ({ chat: renderChat, log: renderLog, tasks: renderTasks, memory: renderMemory, config: renderConfig })[D.tab](body, d);
  if ((D.tab === 'chat' || D.tab === 'log') && keepBottom) body.scrollTop = body.scrollHeight; else body.scrollTop = scrollTop;
  D.lastTab = D.tab;
}

function renderChat(body, d) {
  for (const m of d.chat) {
    const box = el('div', 'msg ' + (m.role === 'user' ? 'user' : m.role === 'error' ? 'error' : m.role === 'notify' ? 'assistant notify' : 'assistant'));
    if (m.role === 'user') { box.textContent = m.content; body.append(box); continue; }
    const who = el('div', 'who');
    who.append(el('span', '', (m.role === 'notify' ? '🔔 ' : '') + `${d.emoji} ${d.name} · ${fmtTime(m.ts)}`));
    if (m.reason && !m.reason.startsWith('messaggio')) who.append(el('span', '', '· ' + m.reason));
    const content = el('div'); content.innerHTML = md(m.content); enhanceCode(content);
    box.append(who, content);
    if (m.role === 'assistant') {
      const fb = el('div', 'fb');
      const up = el('button', 'icon' + (m.feedback === 'up' ? ' on' : ''), '👍'); up.title = 'Utile: il dot impara questa preferenza';
      const down = el('button', 'icon' + (m.feedback === 'down' ? ' on' : ''), '👎'); down.title = 'Non utile: spiega cosa preferisci';
      up.onclick = () => lab.dots.feedback(d.id, m.id, true, '');
      down.onclick = async () => { const note = await askText('Cosa avresti preferito? (facoltativo, Invio per saltare)'); lab.dots.feedback(d.id, m.id, false, note || ''); };
      fb.append(up, down); box.append(fb);
    }
    body.append(box);
  }
  if (d.rt.running) body.append(el('div', 'msg hint cursor', d.rt.status === 'attende approvazione' ? 'In attesa della tua approvazione (in alto) ' : 'Al lavoro… (vedi «Attività») '));
}

function renderLog(body, d) {
  const ICON = { run: '⏯', tool: '🔧', result: '↳', say: '💬', think: '💭', memory: '🧠', task: '☑', approval: '🔐', error: '⚠', control: '🎛', feedback: '👍', idle: '·', limit: '⛔', config: '⚙' };
  if (!d.log.length) body.append(el('div', 'msg hint', 'Nessuna attività ancora.'));
  for (const l of d.log.slice(-300)) {
    const row = el('div', 'logrow t-' + l.type);
    row.append(el('span', 'lt', fmtTime(l.ts)), el('span', 'li', ICON[l.type] || '•'));
    const tx = el('span', 'lx', l.text);
    if (l.text.length > 220) { tx.textContent = l.text.slice(0, 220) + '…'; tx.title = 'Clic per espandere'; tx.onclick = () => (tx.textContent = l.text); }
    row.append(tx); body.append(row);
  }
}

function renderTasks(body, d) {
  const bar = el('div', 'rowbar');
  const add = el('button', '', '＋ Task'); add.onclick = async () => { const t = await askText('Titolo del task'); if (t) lab.dots.taskAdd(d.id, { title: t }); };
  bar.append(add, el('span', 'small', 'Clic sull\'icona per cambiare stato; il dot aggiorna il piano da solo.'));
  body.append(bar);
  if (!d.tasks.length) body.append(el('div', 'msg hint', 'Nessun task. Il dot scompone l\'incarico in task quando lavora; puoi aggiungerne tu.'));
  const draw = (parent, depth) => d.tasks.filter(t => (t.parent || null) === parent).forEach(t => {
    const row = el('div', 'taskrow s-' + t.status); row.style.paddingLeft = 6 + depth * 18 + 'px';
    const ic = el('span', 'ti', STATUS_ICON[t.status] || '○'); ic.title = t.status + ' → ' + NEXT_STATUS[t.status];
    ic.onclick = () => lab.dots.taskUpdate(d.id, { id: t.id, status: NEXT_STATUS[t.status] });
    const tt = el('span', 'tt', t.title); if (t.notes) tt.title = t.notes;
    const sub = el('button', 'icon', '↳'); sub.title = 'Aggiungi sotto-task';
    sub.onclick = async () => { const x = await askText('Sotto-task di: ' + t.title); if (x) lab.dots.taskAdd(d.id, { title: x, parent: t.id }); };
    const blk = el('button', 'icon', '⛔'); blk.title = 'Segna bloccato'; blk.onclick = () => lab.dots.taskUpdate(d.id, { id: t.id, status: 'blocked' });
    const del = el('button', 'icon', '🗑'); del.title = 'Elimina'; del.onclick = () => lab.dots.taskRemove(d.id, t.id);
    row.append(ic, tt, sub, blk, del);
    if (t.notes) row.append(el('div', 'tn', t.notes));
    body.append(row);
    draw(t.id, depth + 1);
  });
  draw(null, 0);
}

function renderMemory(body, d) {
  const bar = el('div', 'rowbar');
  const add = el('button', '', '＋ Ricorda'); add.onclick = async () => { const t = await askText('Cosa deve ricordare il dot?'); if (t) lab.dots.remember(d.id, t); };
  bar.append(add); body.append(bar);
  body.append(el('h4', '', `Memoria (${d.memory.length})`));
  if (!d.memory.length) body.append(el('div', 'small', 'Vuota. Il dot salva qui fatti e decisioni durature.'));
  for (const m of d.memory) {
    const r = el('div', 'memrow'); r.append(el('span', 'mt', m.text), el('span', 'small', `${m.source} · ${fmtTime(m.ts)}`));
    const x = el('button', 'icon', '🗑'); x.onclick = () => lab.dots.forget(d.id, m.id); r.append(x); body.append(r);
  }
  body.append(el('h4', '', `Preferenze apprese dal feedback (${d.preferences.length})`));
  if (!d.preferences.length) body.append(el('div', 'small', 'Usa 👍 / 👎 sotto le risposte del dot nella chat.'));
  for (const p of d.preferences) {
    const r = el('div', 'memrow'); r.append(el('span', 'mt', p.text));
    const x = el('button', 'icon', '🗑'); x.onclick = () => lab.dots.removePref(d.id, p.id); r.append(x); body.append(r);
  }
  if (d.artifacts.length) {
    body.append(el('h4', '', `Artefatti prodotti (${d.artifacts.length})`));
    for (const a of d.artifacts) { const r = el('div', 'memrow link', '📄 ' + rel(a)); r.onclick = () => openFile(a); body.append(r); }
  }
}

function renderConfig(body, d) {
  const f = el('div', 'cfg');
  const field = (label, input) => { const l = el('label'); l.append(el('span', '', label), input); f.append(l); return input; };
  const inp = (v, type = 'text') => { const i = el('input'); i.type = type; i.value = v ?? ''; return i; };
  const name = field('Nome', inp(d.name));
  const emoji = field('Simbolo (emoji)', inp(d.emoji)); emoji.maxLength = 4;
  const model = el('select');
  for (const o of $('#model').options) { const c = el('option', '', o.textContent); c.value = o.value; model.append(c); }
  if (d.model && ![...model.options].some(o => o.value === d.model)) { const c = el('option', '', d.model); c.value = d.model; model.append(c); }
  model.value = d.model || $('#model').value;
  field('Modello Ollama (meglio uno con «tools», es. qwen3:8b)', model);
  const mission = el('textarea'); mission.rows = 6; mission.value = d.mission;
  mission.placeholder = 'Es.: «Ogni giorno controlla che i test del laboratorio passino; se qualcosa si rompe individua la causa, scrivi un rapporto negli artefatti e avvisami.»';
  field('Incarico permanente', mission);

  f.append(el('h4', '', 'Proattività'));
  const schedOn = inp('', 'checkbox'); schedOn.checked = d.schedule.enabled;
  const every = inp(d.schedule.everyMin, 'number'); every.min = 1;
  const r1 = el('label', 'row'); r1.append(schedOn, el('span', '', 'Risvegliati da solo ogni'), every, el('span', '', 'minuti')); f.append(r1);
  const onStart = inp('', 'checkbox'); onStart.checked = d.triggers.onStart;
  const r2 = el('label', 'row'); r2.append(onStart, el('span', '', 'All\'avvio di Lab Studio')); f.append(r2);
  const onFile = inp('', 'checkbox'); onFile.checked = d.triggers.onFileChange;
  const pattern = inp(d.triggers.filePattern); pattern.placeholder = 'es. .py, reports/  (vuoto = tutti)';
  const r3 = el('label', 'row'); r3.append(onFile, el('span', '', 'Quando cambiano file che contengono:'), pattern); f.append(r3);
  const think = inp('', 'checkbox'); think.checked = d.think;
  const r4 = el('label', 'row'); r4.append(think, el('span', '', 'Ragionamento esteso (modelli «thinking», più lento)')); f.append(r4);
  const maxSteps = inp(d.limits.maxSteps, 'number'); const maxRuns = inp(d.limits.maxRunsPerDay, 'number');
  const r5 = el('label', 'row'); r5.append(el('span', '', 'Max passi per ciclo'), maxSteps, el('span', '', 'cicli autonomi al giorno'), maxRuns); f.append(r5);
  if (d.schedule.enabled) f.append(el('div', 'small', 'Prossimo risveglio: ' + fmtTime(d.stats.nextRun) + ' · cicli totali: ' + d.stats.runs));

  f.append(el('h4', '', 'Permessi'));
  const perms = {};
  const grid = el('div', 'perms');
  for (const [cap, label] of Object.entries(D.caps)) {
    const s = el('select');
    for (const [v, t] of Object.entries(POLICY)) { const o = el('option', '', t); o.value = v; s.append(o); }
    s.value = d.permissions[cap] || 'ask'; s.className = 'p-' + s.value; s.onchange = () => (s.className = 'p-' + s.value);
    perms[cap] = s; grid.append(el('span', '', label), s);
  }
  f.append(grid);
  f.append(el('div', 'small', 'La lettura e gli strumenti di memoria/task/artefatti lavorano dentro la cartella del laboratorio. «Chiedi» mette l\'azione nella coda di approvazione in alto e ti manda una notifica.'));

  const bar = el('div', 'rowbar');
  const save = el('button', 'primary', 'Salva');
  save.onclick = async () => {
    await lab.dots.update(d.id, {
      name: name.value.trim() || d.name, emoji: emoji.value.trim() || '●', model: model.value, mission: mission.value, think: think.checked,
      schedule: { enabled: schedOn.checked, everyMin: +every.value || 60 },
      triggers: { onStart: onStart.checked, onFileChange: onFile.checked, filePattern: pattern.value },
      limits: { maxSteps: Math.max(1, +maxSteps.value || 15), maxRunsPerDay: Math.max(1, +maxRuns.value || 48) },
      permissions: Object.fromEntries(Object.entries(perms).map(([k, s]) => [k, s.value])),
    });
    document.activeElement?.blur(); toast('Configurazione salvata'); loadDot();
  };
  const del = el('button', 'danger', 'Elimina dot');
  del.onclick = async () => { if (await lab.confirm(`Eliminare «${d.name}»?`, 'Chat, memoria, task e registro andranno persi. Gli artefatti su disco restano.')) { await lab.dots.remove(d.id); D.current = null; D.dot = null; await refreshList(); if (D.list[0]) selectDot(D.list[0].id); else renderDot(); } };
  bar.append(save, el('div', 'spacer'), del);
  f.append(bar);
  body.append(f);
}

// ------------------------------------------------------------- approvazioni
function renderApprovals(list) {
  D.approvals = list;
  const box = $('#approvals'); box.innerHTML = '';
  for (const a of list) {
    const c = el('div', 'approval');
    c.append(el('div', 'ah', `🔐 ${a.emoji || ''} ${a.dot || ''} chiede: ${a.title}`));
    c.append(el('div', 'small', `Permesso: ${a.capLabel} · ${fmtTime(a.ts)}`));
    if (a.detail) c.append(el('pre', 'ad', a.detail));
    const bar = el('div', 'rowbar');
    const yes = el('button', 'primary', 'Consenti'); yes.onclick = () => lab.dots.decide(a.id, true, false);
    const always = el('button', '', 'Consenti sempre'); always.title = 'Imposta il permesso di questo dot su «Consenti»'; always.onclick = () => lab.dots.decide(a.id, true, true);
    const no = el('button', 'danger', 'Nega'); no.onclick = () => lab.dots.decide(a.id, false, false);
    bar.append(yes, always, no); c.append(bar); box.append(c);
  }
  if (list.length) showRightPane('pane-dots');
  refreshList();
}

// ------------------------------------------------------------- connessioni
async function toggleConnections() {
  const p = $('#conn-pane');
  if (!p.hidden) { p.hidden = true; return; }
  p.hidden = false; p.innerHTML = '';
  p.append(el('h4', '', 'Connessioni alle app'));
  const has = await lab.secrets.has('github');
  const row = el('div', 'cfg');
  const l = el('label'); l.append(el('span', '', 'GitHub — token personale (fine-grained, solo i permessi che vuoi concedere)'));
  const tok = el('input'); tok.type = 'password'; tok.placeholder = has ? '•••••••• (token salvato, cifrato con Windows)' : 'github_pat_…';
  l.append(tok); row.append(l);
  const st = el('div', 'small', has ? 'Token presente.' : 'Nessun token: lo strumento github_api dei dots è disattivato.');
  const bar = el('div', 'rowbar');
  const save = el('button', 'primary', 'Salva'); save.onclick = async () => { if (!tok.value) return; await lab.secrets.set('github', tok.value.trim()); tok.value = ''; check(); };
  const test = el('button', '', 'Verifica'); test.onclick = () => check();
  const rm = el('button', 'danger', 'Rimuovi'); rm.onclick = async () => { await lab.secrets.set('github', ''); st.textContent = 'Token rimosso.'; };
  const check = async () => { st.textContent = 'Verifico…'; const r = await lab.github.check(); st.textContent = r.ok ? `Collegato come ${r.login}.` : 'Non collegato: ' + r.error; };
  bar.append(save, test, rm); row.append(bar, st);
  row.append(el('div', 'small', 'Crea il token su github.com → Settings → Developer settings → Fine-grained tokens. Lab Studio lo conserva cifrato (Windows DPAPI) e lo usa solo per le chiamate github_api, che per default richiedono la tua approvazione.'));
  p.append(row);
}
