/* Lab Studio — renderer: esploratore, editor Monaco, terminali xterm, chat Ollama. */
'use strict';

const $ = s => document.querySelector(s);
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const P = window.lab.path;
// `lab` è già un globale (window.lab, esposto da preload.js).

let S;            // impostazioni (persistite dal processo principale)
let editor;       // istanza Monaco
const files = new Map();   // percorso -> { model, view, saved }
let active = null;         // percorso del file attivo
const tree = { children: new Map(), expanded: new Set() };

function toast(msg, ms = 2600) {
  const t = $('#toast'); t.textContent = msg; t.hidden = false;
  clearTimeout(toast._t); toast._t = setTimeout(() => (t.hidden = true), ms);
}
const rel = p => P.relative(S.workspace, p) || '.';

// ======================================================================= avvio
(async function init() {
  S = await lab.settings.get();
  $('#ws-path').textContent = S.workspace;
  setupSplitters();
  renderQuick();
  await loadMonaco();
  await refreshTree();
  initTerminals();
  initChat();
  bindKeys();
  lab.fs.onChanged(async p => { await refreshTree(); reloadIfClean(p); });
  window.addEventListener('focus', () => refreshTree());
})().catch(err => { console.error(err); toast('Errore di avvio: ' + err.message, 8000); });

// ================================================================== splitters
function setupSplitters() {
  document.querySelectorAll('.splitter').forEach(sp => {
    sp.addEventListener('mousedown', e => {
      e.preventDefault();
      const target = document.getElementById(sp.dataset.target);
      const vertical = sp.classList.contains('v');
      const start = vertical ? e.clientX : e.clientY;
      const size = vertical ? target.offsetWidth : target.offsetHeight;
      sp.classList.add('drag');
      const move = ev => {
        const d = (vertical ? ev.clientX : ev.clientY) - start;
        if (vertical) target.style.width = Math.max(150, sp.dataset.side === 'left' ? size + d : size - d) + 'px';
        else target.style.height = Math.max(60, size - d) + 'px';
        fitTerminal();
      };
      const up = () => { sp.classList.remove('drag'); removeEventListener('mousemove', move); removeEventListener('mouseup', up); };
      addEventListener('mousemove', move); addEventListener('mouseup', up);
    });
  });
}

// ===================================================================== Monaco
function loadMonaco() {
  return new Promise((resolve, reject) => {
    require.config({ paths: { vs: '../node_modules/monaco-editor/min/vs' } });
    require(['vs/editor/editor.main'], () => {
      editor = monaco.editor.create($('#editor'), {
        theme: 'vs-dark', automaticLayout: true, fontSize: 14,
        fontFamily: "'Cascadia Code', Consolas, monospace", fontLigatures: true,
        minimap: { enabled: true }, renderWhitespace: 'selection', tabSize: 4,
        scrollBeyondLastLine: false, smoothScrolling: true, model: null,
      });
      const ask = (id, label, prompt) => editor.addAction({
        id, label, contextMenuGroupId: '0_assistente',
        run: () => askAboutSelection(prompt),
      });
      ask('ask-explain', 'Assistente: spiega', 'Spiega cosa fa questo codice/testo.');
      ask('ask-bugs', 'Assistente: trova problemi', 'Trova bug, errori o punti deboli in questo codice e proponi correzioni.');
      ask('ask-improve', 'Assistente: migliora / rifattorizza', 'Proponi una versione migliorata di questo codice, mantenendo il comportamento.');
      ask('ask-tests', 'Assistente: scrivi test unittest', 'Scrivi test unittest (libreria standard Python) per questo codice, nello stile della cartella tests/.');
      editor.onDidChangeModelContent(() => renderTabs());
      resolve();
    }, reject);
  });
}

async function openFile(p, line) {
  if (!files.has(p)) {
    let r;
    try { r = await lab.fs.read(p); } catch (e) { toast(e.message); return; }
    if (r.binary) { toast('File binario: non apribile nell\'editor'); return; }
    const model = monaco.editor.createModel(r.content, undefined, monaco.Uri.file(p));
    files.set(p, { model, view: null, saved: model.getAlternativeVersionId() });
  }
  activate(p);
  if (line) { editor.revealLineInCenter(line); editor.setPosition({ lineNumber: line, column: 1 }); }
}

function activate(p) {
  if (active && files.has(active)) files.get(active).view = editor.saveViewState();
  active = p;
  const f = p && files.get(p);
  $('#welcome').hidden = !!f;
  editor.setModel(f ? f.model : null);
  if (f && f.view) editor.restoreViewState(f.view);
  if (f) editor.focus();
  renderTabs(); highlightTree(); updateChips();
}

const isDirty = p => { const f = files.get(p); return f && f.model.getAlternativeVersionId() !== f.saved; };

async function saveActive() {
  if (!active) return;
  const f = files.get(active);
  await lab.fs.write(active, f.model.getValue());
  f.saved = f.model.getAlternativeVersionId();
  renderTabs(); toast('Salvato ' + rel(active), 1400);
}

async function closeTab(p) {
  if (isDirty(p) && !(await lab.confirm('Chiudere senza salvare?', rel(p) + ' ha modifiche non salvate.'))) return;
  const f = files.get(p); files.delete(p); f.model.dispose();
  if (active === p) { const rest = [...files.keys()]; active = null; activate(rest[rest.length - 1] || null); }
  else renderTabs();
}

function renderTabs() {
  const bar = $('#tabs'); bar.innerHTML = '';
  for (const p of files.keys()) {
    const t = el('div', 'tab' + (p === active ? ' active' : '') + (isDirty(p) ? ' dirty' : ''));
    t.title = p;
    t.append(el('span', '', P.basename(p)));
    const x = el('span', 'x'); x.onclick = e => { e.stopPropagation(); closeTab(p); };
    t.append(x);
    t.onclick = () => activate(p);
    t.onauxclick = e => { if (e.button === 1) closeTab(p); };
    bar.append(t);
  }
}

async function reloadIfClean(p) {
  const f = files.get(p);
  if (!f || isDirty(p)) return;
  const r = await lab.fs.read(p);
  if (!r.binary && r.content !== f.model.getValue()) { f.model.setValue(r.content); f.saved = f.model.getAlternativeVersionId(); renderTabs(); }
}

// ================================================================ esploratore
const ICONS = { '.py': '🐍', '.md': '📝', '.json': '🔧', '.toml': '🔧', '.txt': '📄', '.js': '📜', '.html': '🌐', '.css': '🎨', '.csv': '📊', '.ps1': '⚡', '.cmd': '⚡', '.bat': '⚡', '.pdf': '📕', '.png': '🖼', '.jpg': '🖼', '.svg': '🖼', '.ipynb': '📓', '.yml': '🔧', '.yaml': '🔧' };

async function loadChildren(dir) {
  try { tree.children.set(dir, await lab.fs.list(dir)); } catch { tree.children.set(dir, []); }
}

async function refreshTree() {
  const dirs = [S.workspace, ...tree.expanded];
  await Promise.all(dirs.map(loadChildren));
  renderTree();
}

function renderTree() {
  const root = $('#tree'); root.innerHTML = '';
  const add = (dir, depth) => {
    for (const it of tree.children.get(dir) || []) {
      const n = el('div', 'node'); n.dataset.path = it.path;
      n.style.paddingLeft = 8 + depth * 14 + 'px';
      const open = tree.expanded.has(it.path);
      n.append(el('span', 'tw', it.dir ? (open ? '▾' : '▸') : ''));
      n.append(el('span', 'ic', it.dir ? (open ? '📂' : '📁') : (ICONS[P.extname(it.name).toLowerCase()] || '📄')));
      n.append(el('span', 'nm', it.name));
      n.title = rel(it.path);
      n.onclick = async () => {
        if (!it.dir) return openFile(it.path);
        if (open) tree.expanded.delete(it.path); else { tree.expanded.add(it.path); await loadChildren(it.path); }
        renderTree();
      };
      n.oncontextmenu = e => { e.preventDefault(); treeMenu(e, it); };
      root.append(n);
      if (it.dir && open) add(it.path, depth + 1);
    }
  };
  add(S.workspace, 0);
  root.oncontextmenu = e => { if (e.target === root) { e.preventDefault(); treeMenu(e, { path: S.workspace, dir: true, name: '' }); } };
  highlightTree();
}

function highlightTree() {
  document.querySelectorAll('#tree .node').forEach(n => n.classList.toggle('active', n.dataset.path === active));
}

function showMenu(e, items) {
  const m = $('#ctxmenu'); m.innerHTML = '';
  for (const [label, fn] of items) { const d = el('div', '', label); d.onclick = () => { m.hidden = true; fn(); }; m.append(d); }
  m.hidden = false;
  m.style.left = Math.min(e.clientX, innerWidth - 220) + 'px';
  m.style.top = Math.min(e.clientY, innerHeight - items.length * 28 - 10) + 'px';
}
addEventListener('click', () => ($('#ctxmenu').hidden = true));

function treeMenu(e, it) {
  const dir = it.dir ? it.path : P.dirname(it.path);
  const items = [
    ['Nuovo file…', () => newEntry(dir, false)],
    ['Nuova cartella…', () => newEntry(dir, true)],
  ];
  if (it.path !== S.workspace) {
    items.push(['Rinomina…', () => renameEntry(it)]);
    items.push(['Sposta nel cestino', () => trashEntry(it)]);
  }
  if (!it.dir) items.push(['Aggiungi alla chat come contesto', () => addFileToChat(it.path)]);
  if (!it.dir && /\.py$/i.test(it.path)) items.push(['Esegui con Python nel terminale', () => runInTerminal(`python "${rel(it.path)}"`)]);
  items.push(['Apri terminale qui', () => newTerminal(dir)]);
  items.push(['Copia percorso relativo', () => navigator.clipboard.writeText(rel(it.path))]);
  items.push(['Mostra in Esplora risorse', () => lab.fs.reveal(it.path)]);
  showMenu(e, items);
}

async function newEntry(dir, isDir) {
  const name = await askText(isDir ? 'Nome della nuova cartella' : 'Nome del nuovo file (anche sottocartelle/percorso.py)');
  if (!name) return;
  const p = P.join(dir, name);
  try { await lab.fs.create(p, isDir); } catch (e) { return toast(e.message); }
  tree.expanded.add(dir); await refreshTree();
  if (!isDir) openFile(p);
}
async function renameEntry(it) {
  const name = await askText('Nuovo nome', it.name);
  if (!name || name === it.name) return;
  const to = P.join(P.dirname(it.path), name);
  try { await lab.fs.rename(it.path, to); } catch (e) { return toast(e.message); }
  if (files.has(it.path)) { await closeTab(it.path); openFile(to); }
  refreshTree();
}
async function trashEntry(it) {
  if (!(await lab.confirm('Spostare nel cestino?', rel(it.path)))) return;
  try { await lab.fs.trash(it.path); } catch (e) { return toast(e.message); }
  if (files.has(it.path)) { files.get(it.path).saved = files.get(it.path).model.getAlternativeVersionId(); closeTab(it.path); }
  refreshTree();
}

$('#btn-new-file').onclick = () => newEntry(S.workspace, false);
$('#btn-new-dir').onclick = () => newEntry(S.workspace, true);
$('#btn-refresh').onclick = () => refreshTree();
$('#btn-open-ws').onclick = async () => {
  const ws = await lab.ws.pick(); if (!ws) return;
  S.workspace = ws; $('#ws-path').textContent = ws;
  tree.children.clear(); tree.expanded.clear(); fileIndex = null;
  await refreshTree(); toast('Cartella di lavoro: ' + ws);
};

// =========================================== palette (apri file / chiedi testo)
let fileIndex = null;
async function buildIndex() {
  const out = [];
  const walk = async dir => {
    if (out.length > 8000) return;
    let items; try { items = await lab.fs.list(dir); } catch { return; }
    for (const it of items) { if (it.dir) await walk(it.path); else out.push(it.path); }
  };
  await walk(S.workspace);
  fileIndex = out;
}

function palette({ placeholder, initial = '', items = null, onPick }) {
  const box = $('#palette'), inp = $('#palette-input'), list = $('#palette-list');
  box.hidden = false; inp.placeholder = placeholder; inp.value = initial; inp.focus(); inp.select();
  let sel = 0, shown = [];
  const draw = () => {
    list.innerHTML = '';
    if (!items) return;
    const q = inp.value.toLowerCase().trim();
    shown = items
      .map(p => { const r = rel(p).toLowerCase(), b = P.basename(p).toLowerCase(); return { p, s: !q ? 1 : b.startsWith(q) ? 3 : b.includes(q) ? 2 : r.includes(q) ? 1 : 0 }; })
      .filter(x => x.s > 0).sort((a, b) => b.s - a.s || a.p.length - b.p.length).slice(0, 60);
    sel = Math.min(sel, Math.max(0, shown.length - 1));
    shown.forEach((x, i) => {
      const d = el('div', 'pitem' + (i === sel ? ' sel' : ''));
      d.append(el('span', '', P.basename(x.p)), el('small', '', rel(P.dirname(x.p))));
      d.onmousedown = e => { e.preventDefault(); done(x.p); };
      list.append(d);
    });
  };
  const done = v => { box.hidden = true; inp.onkeydown = inp.oninput = inp.onblur = null; onPick(v); };
  inp.oninput = () => { sel = 0; draw(); };
  inp.onblur = () => done(null);
  inp.onkeydown = e => {
    if (e.key === 'Escape') { e.preventDefault(); done(null); }
    else if (e.key === 'Enter') { e.preventDefault(); done(items ? (shown[sel]?.p ?? null) : inp.value.trim()); }
    else if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(sel + 1, shown.length - 1); draw(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(sel - 1, 0); draw(); }
  };
  draw();
}
const askText = (label, initial) => new Promise(res => palette({ placeholder: label, initial, onPick: res }));
async function quickOpen() {
  if (!fileIndex) await buildIndex();
  palette({ placeholder: 'Cerca un file per nome…', items: fileIndex, onPick: p => p && openFile(p) });
}

// ================================================================= terminali
const terms = new Map(); // id -> { xterm, fit, div, tab }
let activeTerm = null;

function initTerminals() {
  lab.term.onData((id, d) => terms.get(id)?.xterm.write(d));
  lab.term.onExit((id, code) => terms.get(id)?.xterm.write(`\r\n\x1b[90m[processo terminato, codice ${code}]\x1b[0m\r\n`));
  new ResizeObserver(() => fitTerminal()).observe($('#terms'));
  $('#btn-new-term').onclick = () => newTerminal();
  $('#btn-kill-term').onclick = () => killTerminal(activeTerm);
  newTerminal();
}

async function newTerminal(cwd) {
  $('#panel').classList.remove('hidden');
  const div = el('div', 'term'); $('#terms').append(div);
  const xterm = new Terminal({
    fontFamily: "'Cascadia Mono', Consolas, monospace", fontSize: 13, cursorBlink: true, scrollback: 5000,
    theme: { background: '#1e1e1e', foreground: '#cccccc', selectionBackground: '#264f78' },
    allowProposedApi: true,
  });
  const fit = new FitAddon.FitAddon(); xterm.loadAddon(fit);
  xterm.open(div);
  try { fit.fit(); } catch {}
  const info = await lab.term.create({ cols: xterm.cols, rows: xterm.rows, cwd: cwd || S.workspace });
  const id = info.id;
  xterm.onData(d => lab.term.write(id, d));
  xterm.onResize(({ cols, rows }) => lab.term.resize(id, cols, rows));
  // Ctrl+C copia se c'è una selezione, Ctrl+V incolla.
  xterm.attachCustomKeyEventHandler(ev => {
    if (ev.type !== 'keydown' || !ev.ctrlKey) return true;
    if (ev.key === 'c' && xterm.hasSelection()) { navigator.clipboard.writeText(xterm.getSelection()); xterm.clearSelection(); return false; }
    if (ev.key === 'v') { navigator.clipboard.readText().then(t => lab.term.write(id, t)); return false; }
    if (ev.key === '`' || ev.key === 'p' || ev.key === 'l') return false;
    return true;
  });
  const tab = el('div', 'ttab', `${terms.size + 1}: ${info.shell.replace(/\.exe$/, '')}`);
  tab.onclick = () => selectTerminal(id);
  $('#term-tablist').append(tab);
  terms.set(id, { xterm, fit, div, tab });
  selectTerminal(id);
  return id;
}

function selectTerminal(id) {
  activeTerm = id;
  for (const [tid, t] of terms) { t.div.hidden = tid !== id; t.tab.classList.toggle('active', tid === id); }
  fitTerminal(); terms.get(id)?.xterm.focus();
}
function fitTerminal() { const t = terms.get(activeTerm); if (t && !$('#panel').classList.contains('hidden')) try { t.fit.fit(); } catch {} }
function killTerminal(id) {
  const t = terms.get(id); if (!t) return;
  lab.term.kill(id); t.xterm.dispose(); t.div.remove(); t.tab.remove(); terms.delete(id);
  const next = [...terms.keys()].pop();
  if (next) selectTerminal(next); else activeTerm = null;
}
async function runInTerminal(cmd) {
  $('#panel').classList.remove('hidden');
  if (!terms.has(activeTerm)) await newTerminal();
  lab.term.write(activeTerm, cmd + '\r');
  selectTerminal(activeTerm);
}
function togglePanel() { $('#panel').classList.toggle('hidden'); if (!$('#panel').classList.contains('hidden')) fitTerminal(); }

// =========================================================== comandi del lab
const QUICK = [
  ['Test completi', 'python -m unittest discover -s tests -t . -v'],
  ['Riproduci Study A', 'python scripts/run_study_a.py'],
  ['Riproduci Cycle 001', 'python scripts/run_cycle_001.py'],
  ['EXP-N1 dry run', 'python scripts/run_exp_n1.py --dry-run'],
  ['Test SIK', 'python -m unittest tests.test_sik tests.test_sik_v02 tests.test_sik_ecosystem -v'],
  ['Stato git', 'git status; git log --oneline -8'],
  ['Modelli Ollama caricati', 'ollama ps'],
];
function renderQuick() {
  const q = $('#quick'); q.innerHTML = '';
  for (const [label, cmd] of S.quickCommands || QUICK) {
    const b = el('button'); b.append(el('span', '', '▶ ' + label), el('small', '', cmd));
    b.title = cmd; b.onclick = () => runInTerminal(cmd);
    q.append(b);
  }
}

// ======================================================================= chat
const chat = { messages: [], busy: false, reqId: null, chips: [], caps: [], handlers: new Map() };

marked.use({
  gfm: true,
  renderer: {
    html(token) { return esc(token.text ?? token.raw ?? ''); },
    link(token) {
      const text = this.parser.parseInline(token.tokens);
      return /^https?:\/\//i.test(token.href || '') ? `<a href="${esc(token.href)}" target="_blank">${text}</a>` : text;
    },
    image(token) { return esc(token.text || ''); },
  },
});
const md = s => marked.parse(s || '');

const TOOL_DEFS = [
  { name: 'list_dir', description: 'Elenca file e cartelle di una cartella del laboratorio (percorso relativo alla radice).', parameters: { type: 'object', properties: { path: { type: 'string', description: 'cartella, es. "." o "sik"' } }, required: ['path'] } },
  { name: 'read_file', description: 'Legge un file di testo del laboratorio, con numeri di riga. Max 400 righe per chiamata.', parameters: { type: 'object', properties: { path: { type: 'string' }, start_line: { type: 'integer' }, end_line: { type: 'integer' } }, required: ['path'] } },
  { name: 'search_text', description: 'Cerca un testo (case-insensitive) nei file del laboratorio; restituisce file:riga: testo.', parameters: { type: 'object', properties: { query: { type: 'string' }, path: { type: 'string', description: 'sottocartella in cui cercare, default "."' } }, required: ['query'] } },
  { name: 'write_file', description: 'Crea o sovrascrive un file di testo. L\'utente deve approvare.', parameters: { type: 'object', properties: { path: { type: 'string' }, content: { type: 'string' } }, required: ['path', 'content'] } },
  { name: 'run_command', description: 'Esegue un comando PowerShell nella radice del laboratorio (es. python -m unittest ...). L\'utente deve approvare. Restituisce output e codice di uscita.', parameters: { type: 'object', properties: { command: { type: 'string' } }, required: ['command'] } },
].map(f => ({ type: 'function', function: f }));

function initChat() {
  lab.ollama.onChunk((id, p) => chat.handlers.get(id)?.chunk(p));
  lab.ollama.onEnd((id, p) => chat.handlers.get(id)?.end(p));

  $('#temp').value = S.temperature; $('#temp-v').textContent = S.temperature;
  $('#numctx').value = S.numCtx; $('#think').checked = S.think; $('#tools').checked = S.agentTools;
  $('#sysprompt').value = S.systemPrompt;
  $('#temp').oninput = e => { $('#temp-v').textContent = e.target.value; saveS({ temperature: +e.target.value }); };
  $('#numctx').onchange = e => saveS({ numCtx: +e.target.value });
  $('#think').onchange = e => saveS({ think: e.target.checked });
  $('#tools').onchange = e => saveS({ agentTools: e.target.checked });
  $('#sysprompt').onchange = e => saveS({ systemPrompt: e.target.value });
  $('#btn-settings').onclick = () => ($('#settings-pane').hidden = !$('#settings-pane').hidden);
  $('#btn-new-chat').onclick = newChat;
  $('#btn-send').onclick = send;
  $('#btn-stop').onclick = () => chat.reqId && lab.ollama.abort(chat.reqId);
  $('#input').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); send(); } });
  $('#ctx-file').onchange = updateChips;
  $('#model').onchange = async e => { await saveS({ model: e.target.value }); loadCaps(); };

  newChat();
  pollOllama(); setInterval(pollOllama, 15000);
}

async function saveS(patch) { S = await lab.settings.set(patch); }

async function pollOllama() {
  const st = $('#ollama-status');
  try {
    const models = (await lab.ollama.models()).filter(m => !m.embed);
    const loaded = await lab.ollama.ps();
    st.className = 'ok';
    st.querySelector('.label').textContent = `Ollama · ${models.length} modelli`;
    st.title = loaded.length ? 'In memoria: ' + loaded.map(m => m.name).join(', ') : 'Nessun modello in memoria';
    const sel = $('#model');
    const sig = models.map(m => m.name).join('|');
    if (sel.dataset.sig !== sig) {
      sel.dataset.sig = sig; sel.innerHTML = '';
      for (const m of models) {
        const o = el('option', '', `${m.remote ? '☁ ' : ''}${m.name}${m.params ? '  ·  ' + m.params : ''}${m.remote ? '  (cloud)' : ''}`);
        o.value = m.name; sel.append(o);
      }
      const pick = models.find(m => m.name === S.model) || models.find(m => !m.remote) || models[0];
      if (pick) { sel.value = pick.name; if (S.model !== pick.name) await saveS({ model: pick.name }); loadCaps(); }
    }
  } catch (e) {
    st.className = 'err';
    st.querySelector('.label').textContent = 'Ollama non raggiungibile';
    st.title = 'Avvia Ollama (app nella system tray o "ollama serve"). ' + e.message;
  }
}

async function loadCaps() {
  const m = $('#model').value; if (!m) return;
  chat.caps = (await lab.ollama.show(m)).capabilities || [];
  const remote = /cloud/.test($('#model').selectedOptions[0]?.textContent || '');
  $('#model-info').innerHTML =
    `Capacità di <b>${esc(m)}</b>: ${esc(chat.caps.join(', ') || 'n/d')}` +
    (chat.caps.includes('tools') ? '' : '<br>⚠ Questo modello non supporta gli strumenti: risponde solo col contesto che gli dai.') +
    (remote ? '<br>☁ Modello <b>cloud</b>: i messaggi (e i file inclusi) escono dal PC verso i server di Ollama.' : '');
}

function newChat() {
  if (chat.busy) return;
  chat.messages = []; chat.chips = [];
  const box = $('#messages'); box.innerHTML = '';
  const h = el('div', 'msg hint');
  h.innerHTML = 'Chatta con un modello <b>locale</b> via Ollama. Il file aperto viene incluso come contesto (spunta in basso). ' +
    'Con gli <b>strumenti agente</b> attivi (⚙) il modello può leggere e cercare nei file del laboratorio da solo; ' +
    'scrivere file o eseguire comandi richiede sempre la tua conferma.<br><br>Seleziona del codice e premi <kbd>Ctrl</kbd>+<kbd>L</kbd> per allegarlo, oppure tasto destro → <i>Assistente</i>.';
  box.append(h);
  updateChips();
}

function updateChips() {
  const c = $('#ctx-chips'); c.innerHTML = '';
  if ($('#ctx-file').checked && active) c.append(el('span', 'chip', '📄 ' + rel(active)));
  chat.chips.forEach((ch, i) => {
    const s = el('span', 'chip', ch.label); const x = el('b', '', '×');
    x.onclick = () => { chat.chips.splice(i, 1); updateChips(); };
    s.append(x); c.append(s);
  });
}

function selectionInfo() {
  if (!active || !editor) return null;
  const sel = editor.getSelection(); const text = sel && editor.getModel().getValueInRange(sel);
  if (!text || !text.trim()) return null;
  return { label: `✂ ${P.basename(active)}:${sel.startLineNumber}-${sel.endLineNumber}`, text: `Estratto da ${rel(active)} (righe ${sel.startLineNumber}-${sel.endLineNumber}):\n\`\`\`${editor.getModel().getLanguageId()}\n${text}\n\`\`\`` };
}
function sendSelectionToChat() {
  const s = selectionInfo(); if (!s) return toast('Seleziona prima del testo nell\'editor');
  chat.chips.push(s); updateChips(); $('#input').focus();
}
function askAboutSelection(prompt) {
  const s = selectionInfo();
  if (s) chat.chips.push(s);
  $('#input').value = prompt; updateChips(); send();
}
async function addFileToChat(p) {
  const r = await lab.fs.read(p); if (r.binary) return toast('File binario');
  chat.chips.push({ label: '📎 ' + rel(p), text: `File ${rel(p)}:\n\`\`\`\n${r.content.slice(0, 40000)}\n\`\`\`` });
  updateChips();
}

function contextBlock() {
  const parts = [];
  if ($('#ctx-file').checked && active && files.has(active)) {
    const content = files.get(active).model.getValue();
    const pos = editor.getPosition();
    parts.push(`File aperto nell'editor: ${rel(active)}${pos ? ` (cursore alla riga ${pos.lineNumber})` : ''}\n\`\`\`${files.get(active).model.getLanguageId()}\n${content.length > 30000 ? content.slice(0, 30000) + '\n… [troncato]' : content}\n\`\`\``);
  }
  for (const c of chat.chips) parts.push(c.text);
  return parts;
}

function scrollChat() { const m = $('#messages'); if (m.scrollHeight - m.scrollTop - m.clientHeight < 200) m.scrollTop = m.scrollHeight; }

async function send() {
  const text = $('#input').value.trim();
  if (!text || chat.busy) return;
  const model = $('#model').value;
  if (!model) return toast('Nessun modello Ollama disponibile');
  const ctx = contextBlock();
  const labels = [];
  if ($('#ctx-file').checked && active) labels.push('📄 ' + rel(active));
  chat.chips.forEach(c => labels.push(c.label));
  const u = el('div', 'msg user');
  if (labels.length) u.append(el('span', 'ctx', labels.join('   ')));
  u.append(document.createTextNode(text));
  $('#messages').append(u); $('#messages').scrollTop = 1e9;
  $('#input').value = ''; chat.chips = []; updateChips();

  chat.messages.push({ role: 'user', content: (ctx.length ? ctx.join('\n\n') + '\n\n---\n' : '') + text });
  chat.busy = true; $('#btn-send').hidden = true; $('#btn-stop').hidden = false;
  try { await agentLoop(model); }
  finally { chat.busy = false; chat.reqId = null; $('#btn-send').hidden = false; $('#btn-stop').hidden = true; }
}

async function agentLoop(model) {
  const useTools = S.agentTools && chat.caps.includes('tools');
  for (let step = 0; step < 12; step++) {
    const r = await streamOnce(model, useTools);
    if (!r.ok) return;
    const msg = { role: 'assistant', content: r.content };
    if (r.tool_calls.length) msg.tool_calls = r.tool_calls;
    chat.messages.push(msg);
    if (!r.tool_calls.length) return;
    for (const tc of r.tool_calls) {
      const name = tc.function?.name; let args = tc.function?.arguments || {};
      if (typeof args === 'string') { try { args = JSON.parse(args); } catch { args = {}; } }
      const card = el('div', 'toolcall');
      const short = name === 'write_file' ? { path: args.path, content: `(${(args.content || '').length} caratteri)` } : args;
      card.innerHTML = `🔧 <b>${esc(name)}</b> ${esc(JSON.stringify(short))} <span class="cursor"></span>`;
      $('#messages').append(card); scrollChat();
      const out = await lab.tool.run(name, args);
      card.innerHTML = `🔧 <b>${esc(name)}</b> ${esc(JSON.stringify(short))}<details><summary>risultato (${out.length} caratteri)</summary><pre>${esc(out.slice(0, 8000))}</pre></details>`;
      chat.messages.push({ role: 'tool', tool_name: name, content: out.slice(0, 24000) });
      if (name === 'write_file') { await refreshTree(); }
    }
  }
}

function streamOnce(model, useTools) {
  return new Promise(resolve => {
    const id = 'r' + Date.now() + Math.random().toString(36).slice(2, 7);
    chat.reqId = id;
    const box = el('div', 'msg assistant');
    const who = el('div', 'who'); who.append(el('span', '', model)); const stat = el('span'); who.append(stat);
    const think = el('details', 'think'); think.hidden = true;
    const thinkBody = el('div', 'body'); think.append(el('summary', '', 'Ragionamento'), thinkBody);
    const body = el('div', 'cursor');
    box.append(who, think, body); $('#messages').append(box); scrollChat();
    let content = '', thinking = '', calls = [], raf = 0;
    const paint = () => { raf = 0; body.innerHTML = md(content); thinkBody.textContent = thinking; scrollChat(); };

    chat.handlers.set(id, {
      chunk(p) {
        content += p.content; thinking += p.thinking;
        if (p.thinking) { think.hidden = false; if (!content) think.open = true; }
        if (p.content && think.open && thinking) think.open = false;
        if (p.tool_calls) calls.push(...p.tool_calls);
        if (p.stats && p.stats.eval_duration) stat.textContent = `· ${p.stats.eval_count} token · ${(p.stats.eval_count / (p.stats.eval_duration / 1e9)).toFixed(1)} tok/s`;
        if (!raf) raf = requestAnimationFrame(paint);
      },
      end(p) {
        chat.handlers.delete(id);
        cancelAnimationFrame(raf); paint(); body.classList.remove('cursor');
        if (!content.trim() && !calls.length && p.ok) { box.remove(); }
        else enhanceCode(body);
        if (!p.ok) {
          const err = el('div', 'msg ' + (p.aborted ? 'hint' : 'error'), p.aborted ? 'Generazione interrotta.' : 'Errore: ' + p.error);
          $('#messages').append(err); scrollChat();
        }
        resolve({ ok: p.ok, content, tool_calls: calls });
      },
    });

    const body_ = {
      model,
      messages: [{ role: 'system', content: S.systemPrompt + `\nRadice del laboratorio: ${S.workspace}` }, ...chat.messages],
      options: { temperature: S.temperature, num_ctx: S.numCtx },
    };
    if (chat.caps.includes('thinking')) body_.think = !!S.think;
    if (useTools) body_.tools = TOOL_DEFS;
    lab.ollama.chat(id, body_);
  });
}

const SHELL_LANGS = /^(powershell|ps1|ps|pwsh|bash|sh|shell|console|cmd|bat|batch)$/i;
function enhanceCode(root) {
  root.querySelectorAll('pre > code').forEach(code => {
    const lang = (code.className.match(/language-(\S+)/) || [])[1] || '';
    const bar = el('div', 'code-bar'); bar.append(el('span', 'lang', lang));
    const btn = (label, title, fn) => { const b = el('button', '', label); b.title = title; b.onclick = fn; bar.append(b); };
    btn('Copia', 'Copia negli appunti', () => { navigator.clipboard.writeText(code.textContent); toast('Copiato', 1000); });
    btn('Inserisci', 'Inserisci nell\'editor (sostituisce la selezione)', () => {
      if (!active) return toast('Apri prima un file');
      const sel = editor.getSelection();
      editor.executeEdits('assistente', [{ range: sel, text: code.textContent.replace(/\n$/, ''), forceMoveMarkers: true }]);
      editor.focus();
    });
    btn('Nuovo file', 'Salva questo blocco in un nuovo file', async () => {
      const ext = { python: '.py', py: '.py', javascript: '.js', js: '.js', json: '.json', markdown: '.md', md: '.md', powershell: '.ps1', html: '.html', css: '.css', toml: '.toml', yaml: '.yml' }[lang.toLowerCase()] || '.txt';
      const name = await askText('Percorso del nuovo file (relativo alla radice)', 'nuovo' + ext); if (!name) return;
      const p = P.join(S.workspace, name);
      try { await lab.fs.create(p, false); await lab.fs.write(p, code.textContent); } catch (e) { return toast(e.message); }
      await refreshTree(); openFile(p);
    });
    if (SHELL_LANGS.test(lang) || (!lang && /^(python|git|ollama|pip|cd|ls|dir)\b/.test(code.textContent.trim())))
      btn('▶ Terminale', 'Esegui nel terminale attivo', () => runInTerminal(code.textContent.trim()));
    code.parentElement.insertBefore(bar, code);
  });
}

// =================================================================== tastiera
function bindKeys() {
  addEventListener('keydown', e => {
    if (!e.ctrlKey) return;
    const k = e.key.toLowerCase();
    // Nel terminale lascia passare le scorciatoie della shell (Ctrl+W, Ctrl+N, …).
    if (e.target.closest && e.target.closest('#terms') && !(k === 'p' || e.code === 'Backquote')) return;
    if (k === 'p' && !e.shiftKey) { e.preventDefault(); quickOpen(); }
    else if (k === 's') { e.preventDefault(); saveActive(); }
    else if (e.key === '`' || e.code === 'Backquote') { e.preventDefault(); e.shiftKey ? newTerminal() : togglePanel(); }
    else if (k === 'w') { e.preventDefault(); if (active) closeTab(active); }
    else if (k === 'l') { e.preventDefault(); sendSelectionToChat(); }
    else if (k === 'n' && !e.shiftKey) { e.preventDefault(); newEntry(S.workspace, false); }
  }, true);
}
