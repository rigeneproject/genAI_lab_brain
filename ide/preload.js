'use strict';
const { contextBridge, ipcRenderer } = require('electron');
const path = require('path');

const on = (ch, cb) => { const h = (_e, ...a) => cb(...a); ipcRenderer.on(ch, h); return () => ipcRenderer.removeListener(ch, h); };

contextBridge.exposeInMainWorld('lab', {
  path: {
    join: (...p) => path.join(...p),
    dirname: p => path.dirname(p),
    basename: p => path.basename(p),
    extname: p => path.extname(p),
    relative: (a, b) => path.relative(a, b),
    sep: path.sep,
  },
  settings: { get: () => ipcRenderer.invoke('settings:get'), set: p => ipcRenderer.invoke('settings:set', p) },
  ws: { pick: () => ipcRenderer.invoke('ws:pick') },
  fs: {
    list: d => ipcRenderer.invoke('fs:list', d),
    read: f => ipcRenderer.invoke('fs:read', f),
    write: (f, c) => ipcRenderer.invoke('fs:write', f, c),
    create: (p, isDir) => ipcRenderer.invoke('fs:create', p, isDir),
    rename: (a, b) => ipcRenderer.invoke('fs:rename', a, b),
    trash: p => ipcRenderer.invoke('fs:trash', p),
    reveal: p => ipcRenderer.invoke('fs:reveal', p),
    onChanged: cb => on('fs:changed', cb),
  },
  confirm: (t, d) => ipcRenderer.invoke('confirm', t, d),
  term: {
    create: o => ipcRenderer.invoke('term:create', o),
    write: (id, d) => ipcRenderer.send('term:write', id, d),
    resize: (id, c, r) => ipcRenderer.send('term:resize', id, c, r),
    kill: id => ipcRenderer.send('term:kill', id),
    onData: cb => on('term:data', cb),
    onExit: cb => on('term:exit', cb),
  },
  ollama: {
    models: () => ipcRenderer.invoke('ollama:models'),
    show: m => ipcRenderer.invoke('ollama:show', m),
    ps: () => ipcRenderer.invoke('ollama:ps'),
    chat: (id, body) => ipcRenderer.invoke('ollama:chat', id, body),
    abort: id => ipcRenderer.send('ollama:abort', id),
    onChunk: cb => on('ollama:chunk', cb),
    onEnd: cb => on('ollama:end', cb),
  },
  tool: { run: (name, args) => ipcRenderer.invoke('tool:run', name, args) },
  // contextBridge non trasporta i Proxy: le funzioni vanno elencate.
  dots: Object.fromEntries([
    'list', 'get', 'create', 'update', 'remove', 'send', 'run', 'stop', 'pause', 'read', 'feedback',
    'remember', 'forget', 'removePref', 'taskAdd', 'taskUpdate', 'taskRemove', 'approvals', 'decide',
    'browser', 'caps', 'open',
  ].map(k => [k, (...a) => ipcRenderer.invoke('dots:' + k, ...a)]).concat([
    ['onChanged', cb => on('dots:changed', cb)],
    ['onApprovals', cb => on('dots:approvals', cb)],
    ['onFocus', cb => on('dots:focus', cb)],
  ])),
  secrets: { has: n => ipcRenderer.invoke('secrets:has', n), set: (n, v) => ipcRenderer.invoke('secrets:set', n, v) },
  github: { check: () => ipcRenderer.invoke('github:check') },
});
