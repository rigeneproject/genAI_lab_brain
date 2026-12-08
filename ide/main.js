// Lab Studio — processo principale Electron.
// File system, terminali (PTY) e chiamate a Ollama vivono qui; il renderer
// li usa solo tramite l'API esposta in preload.js.
'use strict';

const { app, BrowserWindow, ipcMain, dialog, shell, Menu } = require('electron');
const path = require('path');
const fs = require('fs');
const fsp = fs.promises;
const os = require('os');
const { spawn } = require('child_process');

let pty = null;
try { pty = require('@lydell/node-pty'); } catch (e) { console.warn('node-pty non disponibile, uso fallback:', e.message); }

// ---------------------------------------------------------------- impostazioni
const SETTINGS_FILE = path.join(app.getPath('userData'), 'settings.json');
// Da sorgente (ide/ nel repo) la cartella di lavoro è il laboratorio; nella
// versione pacchettizzata si parte dai Documenti e si chiede al primo avvio.
const DEFAULT_ROOT = app.isPackaged ? app.getPath('documents') : path.resolve(__dirname, '..');
const FIRST_RUN = !fs.existsSync(path.join(app.getPath('userData'), 'settings.json'));
const DEFAULTS = {
  workspace: DEFAULT_ROOT,
  ollamaUrl: 'http://127.0.0.1:11434',
  model: '',
  temperature: 0.4,
  numCtx: 8192,
  think: false,
  agentTools: true,
  systemPrompt:
    'Sei l\'assistente del laboratorio digitale genAI_lab_brain (Rigene Project). ' +
    'Rispondi in italiano, in modo preciso e conciso. Quando proponi codice usa blocchi ``` con il linguaggio. ' +
    'Se hai a disposizione gli strumenti, leggi i file del laboratorio prima di rispondere su di essi invece di indovinare.',
};

function loadSettings() {
  try { return { ...DEFAULTS, ...JSON.parse(fs.readFileSync(SETTINGS_FILE, 'utf8')) }; }
  catch { return { ...DEFAULTS }; }
}
let settings = loadSettings();
function saveSettings() {
  fs.mkdirSync(path.dirname(SETTINGS_FILE), { recursive: true });
  fs.writeFileSync(SETTINGS_FILE, JSON.stringify(settings, null, 2));
}
if (!fs.existsSync(settings.workspace)) settings.workspace = DEFAULT_ROOT;

// ------------------------------------------------------------------ finestra
let win;
function createWindow() {
  win = new BrowserWindow({
    width: 1500, height: 940, minWidth: 900, minHeight: 600,
    backgroundColor: '#1e1e1e',
    title: 'Lab Studio',
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: false,
    },
  });
  Menu.setApplicationMenu(null);
  win.on('closed', () => { win = null; quitting = true; app.quit(); });
  if (app.isPackaged && FIRST_RUN) {
    const r = dialog.showOpenDialogSync({
      title: 'Lab Studio — scegli la cartella del laboratorio (es. genAI_lab_brain)',
      properties: ['openDirectory'], defaultPath: DEFAULT_ROOT,
    });
    if (r && r[0]) settings.workspace = r[0];
    saveSettings();
  }
  win.loadFile(path.join(__dirname, 'renderer', 'index.html'));
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  win.webContents.on('before-input-event', (_e, input) => {
    if (input.type === 'keyDown' && input.key === 'F12') win.webContents.toggleDevTools();
    if (input.type === 'keyDown' && input.control && input.key.toLowerCase() === 'r' && input.shift) win.reload();
  });
}

// ------------------------------------------------- Dots, tray, notifiche
const { DotsEngine, CAPS } = require('./dots/engine');
const { Tray, nativeImage, safeStorage } = require('electron');
let dots, tray;
let quitting = false;

const SECRETS_FILE = path.join(app.getPath('userData'), 'secrets.json');
const secrets = {
  all() { try { return JSON.parse(fs.readFileSync(SECRETS_FILE, 'utf8')); } catch { return {}; } },
  get(name) {
    const v = this.all()[name]; if (!v) return '';
    try { return safeStorage.decryptString(Buffer.from(v, 'base64')); } catch { return ''; }
  },
  set(name, value) {
    const all = this.all();
    if (!value) delete all[name];
    else all[name] = safeStorage.encryptString(value).toString('base64');
    fs.writeFileSync(SECRETS_FILE, JSON.stringify(all));
  },
};

function focusApp(dotId) {
  if (!win) return;
  win.show(); if (win.isMinimized()) win.restore(); win.focus();
  if (dotId) win.webContents.send('dots:focus', dotId);
}

function trayIcon() {
  // Icona 16x16 generata: un punto azzurro (BGRA).
  const n = 16, buf = Buffer.alloc(n * n * 4);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const d = Math.hypot(x - 7.5, y - 7.5), o = (y * n + x) * 4;
    const a = Math.max(0, Math.min(1, 6.5 - d));
    buf[o] = 0xff; buf[o + 1] = 0xa3; buf[o + 2] = 0x4f; buf[o + 3] = Math.round(a * 255);
  }
  return nativeImage.createFromBitmap(buf, { width: n, height: n });
}

function setupTray() {
  tray = new Tray(trayIcon());
  tray.setToolTip('Lab Studio — Dots attivi in background');
  const refresh = () => {
    const list = dots.list();
    tray.setContextMenu(Menu.buildFromTemplate([
      { label: 'Apri Lab Studio', click: () => focusApp() },
      { type: 'separator' },
      ...list.map(d => ({ label: `${d.emoji} ${d.name} — ${d.status}`, click: () => focusApp(d.id) })),
      { type: 'separator' },
      { label: 'Esci (ferma i Dots)', click: () => { quitting = true; app.quit(); } },
    ]));
  };
  refresh(); dots.on('changed', () => { clearTimeout(setupTray.t); setupTray.t = setTimeout(refresh, 1000); });
  tray.on('click', () => focusApp());
}

app.whenReady().then(() => {
  if (!gotLock) return;
  app.setAppUserModelId('LabStudio');
  createWindow();
  dots = new DotsEngine({
    dataDir: path.join(app.getPath('userData'), 'dots'),
    getSettings: () => settings,
    focusApp,
    secrets,
  });
  const pending = new Map();
  dots.on('changed', id => {
    clearTimeout(pending.get(id));
    pending.set(id, setTimeout(() => win && !win.isDestroyed() && win.webContents.send('dots:changed', id), 120));
  });
  dots.on('approvals', () => win && !win.isDestroyed() && win.webContents.send('dots:approvals', dots.listApprovals()));
  dots.on('fs', p => win && !win.isDestroyed() && win.webContents.send('fs:changed', p));
  dots.start();
  setupTray();
  // Chiudere la finestra la nasconde nella tray finché ci sono Dots attivi.
  win.on('close', e => {
    if (quitting || settings.quitOnClose) return;
    const active = dots.list().some(d => !d.paused);
    if (active) {
      e.preventDefault(); win.hide();
      if (!settings.trayHintShown) {
        tray.displayBalloon?.({ title: 'Lab Studio continua in background', content: 'I Dots restano attivi. Usa l\'icona nella tray per riaprire o uscire.' });
        settings.trayHintShown = true; saveSettings();
      }
    }
  });
});
app.on('before-quit', () => { quitting = true; dots?.stopAll(); });
app.on('window-all-closed', () => { killAllTerminals(); app.quit(); });
const gotLock = app.requestSingleInstanceLock();
if (!gotLock) app.quit(); else app.on('second-instance', () => focusApp());

// IPC dei Dots
ipcMain.handle('dots:list', () => dots.list());
ipcMain.handle('dots:get', (_e, id) => dots.get(id));
ipcMain.handle('dots:create', (_e, p) => dots.create(p || {}));
ipcMain.handle('dots:update', (_e, id, patch) => dots.update(id, patch));
ipcMain.handle('dots:remove', (_e, id) => dots.remove(id));
ipcMain.handle('dots:send', (_e, id, text) => dots.send(id, text));
ipcMain.handle('dots:run', (_e, id) => dots.run(id, 'avvio manuale dall\'utente') && true);
ipcMain.handle('dots:stop', (_e, id) => dots.stop(id));
ipcMain.handle('dots:pause', (_e, id, v) => dots.setPaused(id, v));
ipcMain.handle('dots:read', (_e, id) => dots.markRead(id));
ipcMain.handle('dots:feedback', (_e, id, msgId, good, note) => dots.feedback(id, msgId, good, note));
ipcMain.handle('dots:remember', (_e, id, text) => { const d = dots.dots.get(id); return d && dots.remember(d, text, 'utente'); });
ipcMain.handle('dots:forget', (_e, id, memId) => { const d = dots.dots.get(id); return d && dots.forget(d, memId); });
ipcMain.handle('dots:removePref', (_e, id, prefId) => dots.removePref(id, prefId));
ipcMain.handle('dots:taskAdd', (_e, id, t) => { const d = dots.dots.get(id); return d && dots.taskAdd(d, t); });
ipcMain.handle('dots:taskUpdate', (_e, id, t) => { const d = dots.dots.get(id); return d && dots.taskUpdate(d, t); });
ipcMain.handle('dots:taskRemove', (_e, id, tid) => dots.taskRemove(id, tid));
ipcMain.handle('dots:approvals', () => dots.listApprovals());
ipcMain.handle('dots:decide', (_e, apId, ok, always) => dots.decide(apId, ok, always));
ipcMain.handle('dots:browser', (_e, id, show) => dots.showBrowser(id, show));
ipcMain.handle('dots:caps', () => CAPS);
ipcMain.handle('dots:open', (_e, p) => shell.openPath(p));
ipcMain.handle('secrets:has', (_e, name) => !!secrets.get(name));
ipcMain.handle('secrets:set', (_e, name, value) => { secrets.set(name, value); return true; });
ipcMain.handle('github:check', async () => {
  const t = secrets.get('github'); if (!t) return { ok: false, error: 'nessun token' };
  try {
    const r = await fetch('https://api.github.com/user', { headers: { Authorization: 'Bearer ' + t, 'User-Agent': 'lab-studio-dots' } });
    const j = await r.json(); return r.ok ? { ok: true, login: j.login } : { ok: false, error: j.message };
  } catch (e) { return { ok: false, error: e.message }; }
});

// ---------------------------------------------------------- utilità percorsi
const IGNORED = new Set(['.git', 'node_modules', '__pycache__', '.venv', 'venv', '.idea', '.mypy_cache', '.pytest_cache']);

function inWorkspace(p) {
  const root = path.resolve(settings.workspace);
  const abs = path.resolve(root, p);
  const rel = path.relative(root, abs);
  if (rel.startsWith('..') || path.isAbsolute(rel)) throw new Error('Percorso fuori dal workspace: ' + p);
  return abs;
}

async function listDir(abs) {
  const entries = await fsp.readdir(abs, { withFileTypes: true });
  return entries
    .filter(e => !IGNORED.has(e.name))
    .map(e => ({ name: e.name, path: path.join(abs, e.name), dir: e.isDirectory() }))
    .sort((a, b) => (b.dir - a.dir) || a.name.localeCompare(b.name, 'it', { sensitivity: 'base' }));
}

// ---------------------------------------------------------------- IPC: base
ipcMain.handle('settings:get', () => settings);
ipcMain.handle('settings:set', (_e, patch) => { settings = { ...settings, ...patch }; saveSettings(); return settings; });

ipcMain.handle('ws:pick', async () => {
  const r = await dialog.showOpenDialog(win, { properties: ['openDirectory'], defaultPath: settings.workspace });
  if (r.canceled || !r.filePaths[0]) return null;
  settings.workspace = r.filePaths[0]; saveSettings();
  return settings.workspace;
});

ipcMain.handle('fs:list', (_e, dir) => listDir(dir || settings.workspace));
ipcMain.handle('fs:read', async (_e, file) => {
  const st = await fsp.stat(file);
  if (st.size > 5 * 1024 * 1024) throw new Error('File troppo grande per l\'editor (>5 MB)');
  const buf = await fsp.readFile(file);
  if (buf.subarray(0, 8000).includes(0)) return { binary: true, content: '' };
  return { binary: false, content: buf.toString('utf8') };
});
ipcMain.handle('fs:write', async (_e, file, content) => { await fsp.writeFile(file, content, 'utf8'); return true; });
ipcMain.handle('fs:create', async (_e, p, isDir) => {
  if (fs.existsSync(p)) throw new Error('Esiste già: ' + p);
  if (isDir) await fsp.mkdir(p, { recursive: true });
  else { await fsp.mkdir(path.dirname(p), { recursive: true }); await fsp.writeFile(p, ''); }
  return true;
});
ipcMain.handle('fs:rename', async (_e, from, to) => { await fsp.rename(from, to); return true; });
ipcMain.handle('fs:trash', async (_e, p) => { await shell.trashItem(p); return true; });
ipcMain.handle('fs:reveal', (_e, p) => { shell.showItemInFolder(p); return true; });
ipcMain.handle('confirm', async (_e, title, detail) => {
  const r = await dialog.showMessageBox(win, {
    type: 'question', buttons: ['Consenti', 'Annulla'], defaultId: 1, cancelId: 1, title, message: title, detail,
  });
  return r.response === 0;
});

// ------------------------------------------------------------ IPC: terminali
const terms = new Map();
let termSeq = 0;

function defaultShell() {
  const pwsh = path.join(process.env.ProgramFiles || 'C:\\Program Files', 'PowerShell', '7', 'pwsh.exe');
  if (fs.existsSync(pwsh)) return pwsh;
  return process.platform === 'win32' ? 'powershell.exe' : (process.env.SHELL || '/bin/bash');
}

ipcMain.handle('term:create', (_e, { cols, rows, cwd, shellPath }) => {
  const id = ++termSeq;
  const sh = shellPath || defaultShell();
  const opts = { cwd: cwd || settings.workspace, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } };
  if (pty) {
    const p = pty.spawn(sh, ['-NoLogo'], { name: 'xterm-256color', cols: cols || 100, rows: rows || 30, ...opts });
    p.onData(d => win && win.webContents.send('term:data', id, d));
    p.onExit(({ exitCode }) => { terms.delete(id); win && win.webContents.send('term:exit', id, exitCode); });
    terms.set(id, { write: d => p.write(d), resize: (c, r) => p.resize(c, r), kill: () => p.kill() });
  } else {
    // Fallback senza PTY: niente colori/interattività avanzata ma funziona.
    const p = spawn(sh, ['-NoLogo', '-NoExit', '-Command', '-'], { ...opts, windowsHide: true });
    const send = d => win && win.webContents.send('term:data', id, d.toString().replace(/\n/g, '\r\n'));
    p.stdout.on('data', send); p.stderr.on('data', send);
    p.on('exit', c => { terms.delete(id); win && win.webContents.send('term:exit', id, c); });
    terms.set(id, { write: d => { p.stdin.write(d.replace(/\r/g, '\n')); send(d.replace(/\r/g, '\n')); }, resize: () => {}, kill: () => p.kill() });
  }
  return { id, shell: path.basename(sh), pty: !!pty };
});
ipcMain.on('term:write', (_e, id, d) => terms.get(id)?.write(d));
ipcMain.on('term:resize', (_e, id, c, r) => { try { terms.get(id)?.resize(c, r); } catch {} });
ipcMain.on('term:kill', (_e, id) => { terms.get(id)?.kill(); terms.delete(id); });
function killAllTerminals() { for (const t of terms.values()) { try { t.kill(); } catch {} } terms.clear(); }

// --------------------------------------------------------------- IPC: Ollama
ipcMain.handle('ollama:models', async () => {
  const r = await fetch(settings.ollamaUrl + '/api/tags');
  if (!r.ok) throw new Error('Ollama ha risposto ' + r.status);
  const j = await r.json();
  return (j.models || []).map(m => ({
    name: m.name,
    size: m.size,
    remote: !!m.remote_host || /:cloud$|-cloud$/.test(m.name),
    family: m.details?.family || '',
    params: m.details?.parameter_size || '',
    embed: /embed/i.test(m.name) || /bert/i.test(m.details?.family || ''),
  }));
});

ipcMain.handle('ollama:show', async (_e, model) => {
  const r = await fetch(settings.ollamaUrl + '/api/show', { method: 'POST', body: JSON.stringify({ model }) });
  if (!r.ok) return { capabilities: [] };
  const j = await r.json();
  return { capabilities: j.capabilities || [] };
});

ipcMain.handle('ollama:ps', async () => {
  try { const r = await fetch(settings.ollamaUrl + '/api/ps'); return (await r.json()).models || []; }
  catch { return []; }
});

const chats = new Map();
// Una chiamata /api/chat in streaming. Gli eventi tornano al renderer come
// 'ollama:chunk' (contenuto, ragionamento, tool_calls) e 'ollama:end'.
ipcMain.handle('ollama:chat', async (_e, reqId, body) => {
  const ctrl = new AbortController();
  chats.set(reqId, ctrl);
  const send = (ch, payload) => win && win.webContents.send(ch, reqId, payload);
  try {
    const r = await fetch(settings.ollamaUrl + '/api/chat', {
      method: 'POST', body: JSON.stringify({ ...body, stream: true }), signal: ctrl.signal,
    });
    if (!r.ok) throw new Error('Ollama ' + r.status + ': ' + (await r.text()));
    const reader = r.body.getReader();
    const dec = new TextDecoder();
    let buf = '';
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true });
      let nl;
      while ((nl = buf.indexOf('\n')) >= 0) {
        const line = buf.slice(0, nl).trim(); buf = buf.slice(nl + 1);
        if (!line) continue;
        const j = JSON.parse(line);
        if (j.error) throw new Error(j.error);
        send('ollama:chunk', {
          content: j.message?.content || '',
          thinking: j.message?.thinking || '',
          tool_calls: j.message?.tool_calls || null,
          done: !!j.done,
          stats: j.done ? { eval_count: j.eval_count, eval_duration: j.eval_duration, prompt_eval_count: j.prompt_eval_count } : null,
        });
      }
    }
    send('ollama:end', { ok: true });
  } catch (err) {
    send('ollama:end', { ok: false, aborted: ctrl.signal.aborted, error: String(err.message || err) });
  } finally { chats.delete(reqId); }
  return true;
});
ipcMain.on('ollama:abort', (_e, reqId) => chats.get(reqId)?.abort());

// ------------------------------------------------- strumenti dell'assistente
// Lettura libera dentro il workspace; scrittura ed esecuzione solo con
// conferma esplicita dell'utente (dialog nativo).
async function walk(dir, out, limit) {
  for (const e of await listDir(dir)) {
    if (out.length >= limit) return;
    out.push(e);
    if (e.dir) await walk(e.path, out, limit);
  }
}

const TOOLS = {
  async list_dir({ path: p = '.' }) {
    const abs = inWorkspace(p);
    const items = await listDir(abs);
    return items.map(i => (i.dir ? i.name + '/' : i.name)).join('\n') || '(vuota)';
  },
  async read_file({ path: p, start_line, end_line }) {
    const abs = inWorkspace(p);
    const text = await fsp.readFile(abs, 'utf8');
    const lines = text.split(/\r?\n/);
    const s = Math.max(1, start_line || 1), e = Math.min(lines.length, end_line || Math.min(lines.length, s + 399));
    const body = lines.slice(s - 1, e).map((l, i) => `${s + i}\t${l}`).join('\n');
    return `${p} (righe ${s}-${e} di ${lines.length})\n${body}`;
  },
  async search_text({ query, path: p = '.', max_results = 40 }) {
    const root = inWorkspace(p);
    const files = []; await walk(root, files, 5000);
    const q = query.toLowerCase(); const hits = [];
    for (const f of files) {
      if (f.dir || hits.length >= max_results) continue;
      let txt; try { const st = await fsp.stat(f.path); if (st.size > 1e6) continue; txt = await fsp.readFile(f.path, 'utf8'); } catch { continue; }
      if (txt.includes('\u0000')) continue;
      txt.split(/\r?\n/).forEach((l, i) => {
        if (hits.length < max_results && l.toLowerCase().includes(q))
          hits.push(`${path.relative(settings.workspace, f.path)}:${i + 1}: ${l.trim().slice(0, 200)}`);
      });
    }
    return hits.join('\n') || 'Nessun risultato.';
  },
  async write_file({ path: p, content }) {
    const abs = inWorkspace(p);
    const exists = fs.existsSync(abs);
    const ok = await dialog.showMessageBox(win, {
      type: 'warning', buttons: ['Scrivi file', 'Rifiuta'], defaultId: 1, cancelId: 1,
      title: 'L\'assistente vuole scrivere un file',
      message: (exists ? 'Sovrascrivere ' : 'Creare ') + p + '?',
      detail: content.length > 1500 ? content.slice(0, 1500) + '\n…' : content,
    });
    if (ok.response !== 0) return 'L\'utente ha rifiutato la scrittura.';
    await fsp.mkdir(path.dirname(abs), { recursive: true });
    await fsp.writeFile(abs, content, 'utf8');
    win.webContents.send('fs:changed', abs);
    return `Scritto ${p} (${content.length} caratteri).`;
  },
  async run_command({ command, timeout_s = 120 }) {
    const ok = await dialog.showMessageBox(win, {
      type: 'warning', buttons: ['Esegui', 'Rifiuta'], defaultId: 1, cancelId: 1,
      title: 'L\'assistente vuole eseguire un comando',
      message: 'Eseguire in PowerShell nella cartella del laboratorio?', detail: command,
    });
    if (ok.response !== 0) return 'L\'utente ha rifiutato l\'esecuzione.';
    return await new Promise(resolve => {
      const p = spawn('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', command],
        { cwd: settings.workspace, windowsHide: true, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
      let out = '';
      const add = d => { out += d.toString(); if (out.length > 60000) out = out.slice(-60000); };
      p.stdout.on('data', add); p.stderr.on('data', add);
      const t = setTimeout(() => { p.kill(); out += '\n[timeout]'; }, timeout_s * 1000);
      p.on('close', code => { clearTimeout(t); resolve(`exit code ${code}\n${out.slice(-12000)}`); });
    });
  },
};

ipcMain.handle('tool:run', async (_e, name, args) => {
  const fn = TOOLS[name];
  if (!fn) return `Strumento sconosciuto: ${name}`;
  try { return String(await fn(args || {})); }
  catch (err) { return 'Errore: ' + (err.message || err); }
});
