// Strumenti dei Dots. Ogni strumento dichiara la capacità (cap) che serve:
// la politica di permessi del dot decide se è consentito, negato o va chiesto.
'use strict';

const fs = require('fs');
const fsp = fs.promises;
const path = require('path');
const { spawn } = require('child_process');

const IGNORED = new Set(['.git', 'node_modules', '__pycache__', '.venv', 'venv', '.idea', '.mypy_cache', '.pytest_cache']);

function resolveIn(root, p) {
  const abs = path.resolve(root, p || '.');
  const rel = path.relative(path.resolve(root), abs);
  if (rel.startsWith('..') || path.isAbsolute(rel)) throw new Error('Percorso fuori dal workspace: ' + p);
  return abs;
}
async function listDir(abs) {
  const entries = await fsp.readdir(abs, { withFileTypes: true });
  return entries.filter(e => !IGNORED.has(e.name))
    .map(e => ({ name: e.name, path: path.join(abs, e.name), dir: e.isDirectory() }))
    .sort((a, b) => (b.dir - a.dir) || a.name.localeCompare(b.name));
}
async function walk(dir, out, limit) {
  for (const e of await listDir(dir)) {
    if (out.length >= limit) return;
    out.push(e);
    if (e.dir) await walk(e.path, out, limit);
  }
}
function htmlToText(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<noscript[\s\S]*?<\/noscript>/gi, ' ')
    .replace(/<(br|p|div|li|h[1-6]|tr|section|article)[^>]*>/gi, '\n')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'")
    .replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
}
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36';

// Schemi JSON passati a Ollama.
const fn = (name, description, properties = {}, required = []) =>
  ({ type: 'function', function: { name, description, parameters: { type: 'object', properties, required } } });
const s = (description) => ({ type: 'string', description });
const i = (description) => ({ type: 'integer', description });

const DEFS = {
  list_dir: [fn('list_dir', 'Elenca file e cartelle (percorso relativo alla radice del laboratorio).', { path: s('es. "." o "sik"') }, ['path']), 'read'],
  read_file: [fn('read_file', 'Legge un file di testo con numeri di riga (max 400 righe per chiamata).', { path: s('percorso relativo'), start_line: i('prima riga'), end_line: i('ultima riga') }, ['path']), 'read'],
  search_text: [fn('search_text', 'Cerca un testo nei file del laboratorio. Restituisce file:riga: testo.', { query: s('testo da cercare'), path: s('sottocartella, default ".".') }, ['query']), 'read'],
  write_file: [fn('write_file', 'Crea o sovrascrive un file nel laboratorio.', { path: s('percorso relativo'), content: s('contenuto completo') }, ['path', 'content']), 'write'],
  save_artifact: [fn('save_artifact', 'Salva un artefatto (documento .md, analisi, presentazione .html, dati .csv/.json…) nella cartella degli artefatti del dot. Sempre consentito.', { name: s('nome file, es. "report-settimana.md"'), content: s('contenuto completo') }, ['name', 'content']), null],
  run_command: [fn('run_command', 'Esegue un comando PowerShell nella radice del laboratorio e restituisce output e codice di uscita.', { command: s('comando'), timeout_s: i('timeout in secondi, default 120') }, ['command']), 'exec'],
  web_search: [fn('web_search', 'Cerca sul web (DuckDuckGo). Restituisce titoli, link e estratti.', { query: s('query') }, ['query']), 'web'],
  web_fetch: [fn('web_fetch', 'Scarica una pagina web e ne restituisce il testo.', { url: s('URL http(s)') }, ['url']), 'web'],
  browser_open: [fn('browser_open', 'Apre un URL nel browser dedicato del dot e restituisce testo ed elementi interattivi numerati.', { url: s('URL') }, ['url']), 'browser'],
  browser_read: [fn('browser_read', 'Rilegge la pagina corrente del browser del dot (testo ed elementi numerati).'), 'browser'],
  browser_click: [fn('browser_click', 'Clicca un elemento della pagina corrente indicato dal suo numero [n].', { index: i('numero elemento') }, ['index']), 'browser_act'],
  browser_fill: [fn('browser_fill', 'Scrive un valore in un campo (input/textarea/select) indicato dal suo numero [n].', { index: i('numero elemento'), value: s('valore') }, ['index', 'value']), 'browser_act'],
  browser_submit: [fn('browser_submit', 'Invia il modulo che contiene l\'elemento [n] (o preme Invio).', { index: i('numero elemento') }, ['index']), 'browser_act'],
  github_api: [fn('github_api', 'Chiama la REST API di GitHub con il token collegato. Es. GET /user/repos, GET /repos/{owner}/{repo}/issues, POST /repos/{owner}/{repo}/issues.', { method: s('GET, POST, PATCH, PUT, DELETE'), path: s('percorso API, es. /repos/owner/repo/issues'), body: s('corpo JSON (stringa) per POST/PATCH/PUT') }, ['method', 'path']), 'github'],
  remember: [fn('remember', 'Salva un fatto o una preferenza nella memoria persistente del dot.', { text: s('fatto da ricordare, breve') }, ['text']), null],
  forget: [fn('forget', 'Rimuove un elemento dalla memoria (per id).', { id: s('id memoria') }, ['id']), null],
  task_add: [fn('task_add', 'Aggiunge un task (o sotto-task) al piano del dot.', { title: s('titolo'), parent: s('id del task padre, opzionale'), notes: s('note') }, ['title']), null],
  task_update: [fn('task_update', 'Aggiorna un task: stato (todo, doing, done, blocked), titolo o note.', { id: s('id task'), status: s('todo|doing|done|blocked'), title: s('nuovo titolo'), notes: s('note') }, ['id']), null],
  task_list: [fn('task_list', 'Elenca i task del dot con stato.'), null],
  notify: [fn('notify', 'Invia all\'utente una notifica Windows e un messaggio nella chat del dot (aggiornamenti, risultati, richieste).', { title: s('titolo breve'), message: s('testo') }, ['title', 'message']), 'notify'],
  schedule_next: [fn('schedule_next', 'Decide fra quanti minuti il dot deve risvegliarsi per il prossimo ciclo proattivo.', { minutes: i('minuti, 1-10080') }, ['minutes']), null],
};

const CAPS = {
  read: 'Leggere i file del laboratorio',
  write: 'Scrivere/modificare file del laboratorio',
  exec: 'Eseguire comandi sul PC',
  web: 'Ricerca e lettura web',
  browser: 'Aprire e leggere pagine nel browser',
  browser_act: 'Cliccare e compilare moduli nel browser',
  github: 'Usare GitHub (token collegato)',
  notify: 'Inviare notifiche',
};
const DEFAULT_PERMS = { read: 'allow', write: 'ask', exec: 'ask', web: 'allow', browser: 'allow', browser_act: 'ask', github: 'ask', notify: 'allow' };

// ctx: { root, dot, engine } — engine fornisce memoria, task, browser, notifiche, token.
function makeImpl(ctx) {
  const { root, dot, engine } = ctx;
  return {
    async list_dir({ path: p = '.' }) {
      return (await listDir(resolveIn(root, p))).map(x => (x.dir ? x.name + '/' : x.name)).join('\n') || '(vuota)';
    },
    async read_file({ path: p, start_line, end_line }) {
      const lines = (await fsp.readFile(resolveIn(root, p), 'utf8')).split(/\r?\n/);
      const a = Math.max(1, start_line || 1), b = Math.min(lines.length, end_line || a + 399);
      return `${p} (righe ${a}-${b} di ${lines.length})\n` + lines.slice(a - 1, b).map((l, k) => `${a + k}\t${l}`).join('\n');
    },
    async search_text({ query, path: p = '.' }) {
      const list = []; await walk(resolveIn(root, p), list, 5000);
      const q = String(query).toLowerCase(); const hits = [];
      for (const f of list) {
        if (f.dir || hits.length >= 40) continue;
        let t; try { if ((await fsp.stat(f.path)).size > 1e6) continue; t = await fsp.readFile(f.path, 'utf8'); } catch { continue; }
        if (t.includes('\u0000')) continue;
        t.split(/\r?\n/).forEach((l, k) => { if (hits.length < 40 && l.toLowerCase().includes(q)) hits.push(`${path.relative(root, f.path)}:${k + 1}: ${l.trim().slice(0, 200)}`); });
      }
      return hits.join('\n') || 'Nessun risultato.';
    },
    async write_file({ path: p, content = '' }) {
      const abs = resolveIn(root, p);
      await fsp.mkdir(path.dirname(abs), { recursive: true });
      await fsp.writeFile(abs, content, 'utf8');
      engine.fileChanged(abs);
      return `Scritto ${p} (${content.length} caratteri).`;
    },
    async save_artifact({ name, content = '' }) {
      const dir = engine.artifactDir(dot);
      const abs = path.join(dir, path.basename(name));
      await fsp.mkdir(dir, { recursive: true });
      await fsp.writeFile(abs, content, 'utf8');
      engine.fileChanged(abs);
      engine.addArtifact(dot, abs);
      return `Artefatto salvato: ${path.relative(root, abs)}`;
    },
    async run_command({ command, timeout_s = 120 }) {
      return await new Promise(resolve => {
        const p = spawn('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', command],
          { cwd: root, windowsHide: true, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
        let out = '';
        const add = d => { out += d.toString(); if (out.length > 60000) out = out.slice(-60000); };
        p.stdout.on('data', add); p.stderr.on('data', add);
        const t = setTimeout(() => { p.kill(); out += '\n[timeout]'; }, Math.min(timeout_s, 1800) * 1000);
        ctx.onAbort?.(() => p.kill());
        p.on('close', code => { clearTimeout(t); resolve(`exit code ${code}\n${out.slice(-12000)}`); });
      });
    },
    async web_search({ query }) {
      const r = await fetch('https://html.duckduckgo.com/html/?q=' + encodeURIComponent(query), { headers: { 'User-Agent': UA } });
      const html = await r.text();
      const out = [];
      const re = /<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>([\s\S]*?)<\/a>[\s\S]*?(?:class="result__snippet"[^>]*>([\s\S]*?)<\/a>)?/g;
      let m;
      while ((m = re.exec(html)) && out.length < 8) {
        let href = m[1];
        const u = href.match(/uddg=([^&]+)/); if (u) href = decodeURIComponent(u[1]);
        out.push(`- ${htmlToText(m[2])}\n  ${href}\n  ${htmlToText(m[3] || '')}`);
      }
      return out.join('\n') || 'Nessun risultato (o ricerca bloccata).';
    },
    async web_fetch({ url }) {
      if (!/^https?:\/\//i.test(url)) return 'URL non valido';
      const r = await fetch(url, { headers: { 'User-Agent': UA }, redirect: 'follow', signal: AbortSignal.timeout(30000) });
      const type = r.headers.get('content-type') || '';
      const body = await r.text();
      const text = /html/.test(type) ? htmlToText(body) : body;
      return `${r.status} ${url}\n${text.slice(0, 15000)}${text.length > 15000 ? '\n… [troncato]' : ''}`;
    },
    browser_open: ({ url }) => engine.browser(dot).open(url),
    browser_read: () => engine.browser(dot).read(),
    browser_click: ({ index }) => engine.browser(dot).click(index),
    browser_fill: ({ index, value }) => engine.browser(dot).fill(index, value),
    browser_submit: ({ index }) => engine.browser(dot).submit(index),
    async github_api({ method = 'GET', path: p, body }) {
      const token = engine.githubToken();
      if (!token) return 'GitHub non collegato: chiedi all\'utente di inserire un token in Dots → Connessioni.';
      const r = await fetch('https://api.github.com' + (p.startsWith('/') ? p : '/' + p), {
        method: method.toUpperCase(),
        headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'User-Agent': 'lab-studio-dots', 'X-GitHub-Api-Version': '2022-11-28' },
        body: body && method.toUpperCase() !== 'GET' ? (typeof body === 'string' ? body : JSON.stringify(body)) : undefined,
      });
      const t = await r.text();
      return `${r.status}\n${t.slice(0, 12000)}`;
    },
    remember: ({ text }) => engine.remember(dot, text, 'agente'),
    forget: ({ id }) => engine.forget(dot, id),
    task_add: ({ title, parent, notes }) => engine.taskAdd(dot, { title, parent, notes }),
    task_update: (a) => engine.taskUpdate(dot, a),
    task_list: () => engine.taskText(dot),
    notify: ({ title, message }) => engine.notify(dot, title, message),
    schedule_next: ({ minutes }) => engine.scheduleNext(dot, minutes),
  };
}

// Descrizione leggibile della richiesta, usata nelle approvazioni.
function describe(name, a) {
  switch (name) {
    case 'write_file': return { title: `Scrivere ${a.path}`, detail: String(a.content || '').slice(0, 3000) };
    case 'run_command': return { title: 'Eseguire un comando', detail: a.command };
    case 'browser_click': return { title: `Cliccare l'elemento [${a.index}] nel browser`, detail: '' };
    case 'browser_fill': return { title: `Compilare il campo [${a.index}]`, detail: String(a.value) };
    case 'browser_submit': return { title: `Inviare il modulo dell'elemento [${a.index}]`, detail: '' };
    case 'github_api': return { title: `GitHub ${String(a.method || 'GET').toUpperCase()} ${a.path}`, detail: a.body || '' };
    case 'web_fetch': case 'browser_open': return { title: `Aprire ${a.url}`, detail: '' };
    case 'web_search': return { title: `Cercare sul web: ${a.query}`, detail: '' };
    default: return { title: name, detail: JSON.stringify(a).slice(0, 2000) };
  }
}

module.exports = { DEFS, CAPS, DEFAULT_PERMS, makeImpl, describe, htmlToText };
