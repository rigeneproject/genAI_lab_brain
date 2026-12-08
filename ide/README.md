# Lab Studio

IDE desktop per Windows per lavorare su `genAI_lab_brain` con i modelli LLM locali di **Ollama**.

| Area | Cosa fa |
|---|---|
| **Esploratore** (sinistra) | albero dei file del laboratorio; tasto destro per nuovo file/cartella, rinomina, cestino, «Esegui con Python», «Apri terminale qui», «Aggiungi alla chat» |
| **Comandi del lab** | un clic lancia nel terminale test, Study A, Cycle 001, EXP-N1 dry run, test SIK, stato git |
| **Editor** (centro) | Monaco (lo stesso motore di VS Code): evidenziazione sintassi, schede, ricerca, multi-cursore, minimappa |
| **Terminale** (basso) | PowerShell vero (PTY), più schede, aperto nella radice del laboratorio |
| **Assistente** (destra) | chat in streaming con i modelli Ollama installati; include il file aperto e le selezioni come contesto |

## Avvio

1. Ollama deve essere in esecuzione (icona nella system tray, oppure `ollama serve`).
2. Doppio clic su **`Avvia Lab Studio.cmd`** (la prima volta esegue `npm install`).
3. Facoltativo: `powershell -ExecutionPolicy Bypass -File crea-collegamento-desktop.ps1` crea l'icona sul Desktop e nel menu Start.

Da terminale: `cd ide; npm install; npm start`.

**Versione portatile** (senza Node/npm): scarica `Lab-Studio-<versione>-win-x64.zip` dalle [release](https://github.com/rigeneproject/genAI_lab_brain/releases), estrai e avvia `Lab Studio.exe`; al primo avvio scegli la cartella del laboratorio. Per crearla da sorgente: `cd ide; npm install; npm run package:win` → `ide/dist/`. Novità per versione in [CHANGELOG.md](CHANGELOG.md).

## Assistente

- **Modello**: il menu in alto elenca i modelli di `ollama list` (esclusi quelli di embedding). I modelli `☁ …:cloud` girano sui server di Ollama, non sul PC: ciò che invii, file inclusi, esce dalla macchina.
- **Contesto**: con «includi file aperto» il file attivo viene allegato al messaggio. Seleziona del codice e premi `Ctrl+L` per allegare solo l'estratto; tasto destro nell'editor → *Assistente: spiega / trova problemi / migliora / scrivi test*.
- **Strumenti agente** (⚙, attivi di default, solo per modelli con capacità `tools`, es. `qwen3`, `qwen2.5`): il modello può
  - `list_dir`, `read_file`, `search_text` — liberamente, ma solo dentro la cartella di lavoro;
  - `write_file`, `run_command` — **solo dopo la tua conferma** in una finestra di dialogo che mostra contenuto o comando.
- **Ragionamento**: per i modelli «thinking» (qwen3) la spunta in ⚙ attiva il ragionamento, mostrato in un riquadro richiudibile. Disattivato è molto più veloce.
- Sotto ogni blocco di codice: *Copia*, *Inserisci* (nell'editor, al posto della selezione), *Nuovo file*, *▶ Terminale* (per comandi shell).

Le impostazioni (modello, temperatura, `num_ctx`, prompt di sistema, cartella di lavoro) sono in `%APPDATA%\lab-studio\settings.json`.

## Dots — agenti persistenti e proattivi

Scheda **Dots** nel pannello destro. Ogni dot è un agente locale (Ollama) con un incarico permanente, che lavora anche senza essere interpellato.

| Funzione | Come è realizzata |
|---|---|
| **Chat** | ogni dot ha la sua chat (scheda *Chat*), con lo storico conservato tra una sessione e l'altra |
| **Proattività** | si risveglia da solo: ogni N minuti, all'avvio di Lab Studio, quando cambiano file del laboratorio (filtro per testo nel percorso); può anche decidere il proprio prossimo risveglio (`schedule_next`). Nei cicli autonomi, se non c'è niente da fare, non scrive nulla |
| **Agente persistente** | stato salvato in `%APPDATA%\lab-studio\dots\`; chiudendo la finestra Lab Studio resta nella **tray** e i dots continuano. «Esci» dalla tray li ferma |
| **Memoria contestuale** | `remember`/`forget` + preferenze apprese da 👍 / 👎 (con commento) sotto le risposte; tutto entra nel prompt di ogni ciclo. Scheda *Memoria* per vedere/modificare |
| **Computer locale** | lettura file, ricerca, scrittura file, comandi PowerShell nella cartella del laboratorio |
| **Navigazione web** | `web_search` (DuckDuckGo), `web_fetch`, e un **browser dedicato** per dot (`browser_open/read/click/fill/submit`) con elementi numerati; 🌐 lo mostra per osservarlo |
| **Connessione alle app** | GitHub tramite token personale (🔗 Connessioni), conservato cifrato con Windows DPAPI; strumento `github_api` |
| **Gestione progetti** | piano di task e sotto-task (`task_add/update/list`), scheda *Task* modificabile anche a mano |
| **Artefatti** | `save_artifact` scrive documenti, analisi, presentazioni HTML, CSV in `dots_output/<nome-dot>/` (📁 apre la cartella) |
| **Comunicazione** | `notify`: notifica Windows + messaggio evidenziato nella chat; contatore non letti sulla scheda e voce nella tray |
| **Controllo e supervisione** | scheda *Attività* (ogni ragionamento, strumento e risultato), ▶ esegui ora, ⏸ pausa, ■ stop, limiti di passi per ciclo e cicli al giorno, **coda di approvazioni** |

### Permessi

Per ogni dot, in *Config*, ogni capacità è **Consenti / Chiedi / Nega**. Predefiniti: lettura file, web e lettura browser consentiti; scrittura file, comandi, click e moduli nel browser, GitHub su «Chiedi»; notifiche consentite. «Chiedi» mette l'azione nella coda in alto nel pannello Dots (con notifica Windows): *Consenti*, *Consenti sempre* (cambia il permesso del dot) o *Nega*. Senza risposta entro 30 minuti l'azione è negata. Gli strumenti su «Nega» non vengono nemmeno offerti al modello.

### Modelli consigliati

Servono modelli con capacità `tools`: sul tuo PC **qwen3:8b** (il più affidabile) o qwen3:4b/qwen2.5 (più veloci). gemma3 non supporta gli strumenti: risponde ma non agisce. Il ragionamento esteso è attivo di default per i dots (le risposte restano pulite); disattivarlo in *Config* li rende più veloci.

## Scorciatoie

| Tasti | Azione |
|---|---|
| `Ctrl+S` | salva |
| `Ctrl+P` | apri file per nome |
| `Ctrl+W` | chiudi scheda |
| `Ctrl+N` | nuovo file |
| ``Ctrl+` `` / ``Ctrl+Shift+` `` | mostra/nascondi terminale / nuovo terminale |
| `Ctrl+L` | allega la selezione alla chat |
| `Ctrl+Invio` | invia il messaggio |
| `F12` | strumenti per sviluppatori |

## Struttura

- `main.js` — processo principale: file system, terminali (`@lydell/node-pty`), proxy verso l'API di Ollama, strumenti dell'agente con conferma.
- `preload.js` — API minima esposta alla UI (`window.lab`).
- `dots/engine.js` — motore dei Dots: persistenza, pianificazione, trigger su file, ciclo agente, approvazioni, browser dedicato.
- `dots/tools.js` — strumenti dei Dots con la capacità (permesso) richiesta da ciascuno.
- `renderer/` — interfaccia: Monaco, xterm.js, chat (markdown con HTML disattivato, CSP restrittiva), `dots.js` per il pannello Dots.
