# Lab Studio — novità

## 0.1.0 — prima release (2026-12-08)

Prima versione di Lab Studio: un IDE per Windows con cui lavorare su `genAI_lab_brain` usando i modelli LLM locali di Ollama.

### Download

`Lab-Studio-0.1.0-win-x64.zip` è la versione portatile per Windows 10/11 a 64 bit e non richiede installazione: si estrae lo zip e si avvia `Lab Studio.exe`. Al primo avvio chiede la cartella del laboratorio. Serve [Ollama](https://ollama.com) in esecuzione con almeno un modello scaricato; per assistente e dots si consiglia `qwen3:8b`.

L'eseguibile non è firmato digitalmente, quindi Windows SmartScreen può mostrare un avviso: *Ulteriori informazioni → Esegui comunque*.

### Funzioni

- **Ambiente di lavoro**: editor Monaco con schede e ricerca file (`Ctrl+P`), esploratore dei file, terminale PowerShell reale con più schede, pulsanti per i comandi del laboratorio (test, Study A, Cycle 001, EXP-N1, test SIK, git).
- **Assistente**: chat in streaming con qualsiasi modello Ollama installato. Il file aperto o la selezione (`Ctrl+L`) vengono inclusi come contesto. Il modello può leggere e cercare nei file da solo; per scrivere file o eseguire comandi chiede sempre conferma. I modelli cloud sono segnalati con ☁.
- **Dots**: agenti persistenti e proattivi. Ognuno ha un incarico, una chat, una memoria, le preferenze imparate dal feedback 👍/👎, un piano di task e sotto-task, una cartella di artefatti e un registro delle attività. Si risvegliano a intervalli, all'avvio o quando cambiano dei file. Sanno usare file, PowerShell, ricerca e lettura web, un browser dedicato (clic e moduli), GitHub tramite token cifrato e le notifiche di Windows. Per ogni capacità si può scegliere Consenti, Chiedi o Nega, con una coda di approvazioni. Si possono mettere in pausa o fermare, e restano attivi nella tray anche con la finestra chiusa.

### Limiti noti

- L'interfaccia è solo in italiano.
- Le prestazioni dipendono dal PC: con `qwen3:8b` su CPU si ottengono circa 7–8 token/s, e un ciclo di un dot può durare qualche minuto.
- Gli unici canali di comunicazione dei dots sono le notifiche di Windows e la chat; l'unica app collegabile è GitHub.
- Non c'è ancora l'aggiornamento automatico: le nuove versioni si scaricano dalle release.
