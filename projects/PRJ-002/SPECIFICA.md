# MVL — Linguaggio matematico-vettoriale dei messaggi: specifica tecnica e problemi rilevati

Versione del prototipo: PRJ-002, run R1 e R2 (6–7 dicembre 2026). Codice in `mvl/`; test in
`tests/test_mvl.py` (54); misure in `runs/R1/` e `runs/R2/`. R2 applica le ondate 1–4 delle
revisioni (§11). Questa specifica descrive ciò che il codice fa oggi,
non un progetto futuro. Dove il comportamento è un limite o un difetto, lo dice.

## 1. Scopo e stato

MVL è il formato con cui un membro del laboratorio riporta un risultato quantitativo ad altri
membri. Persegue tre obiettivi:

1. **Meno token.** Le formule ricorrenti e le frasi ricorrenti sono definite una volta in un
   glossario e richiamate per nome (le "brief" della stenografia). I dati del compito sono citati
   invece che riscritti.
2. **Verificabilità.** Ogni valore dichiarato può essere ricalcolato da codice deterministico,
   con le unità di misura, senza chiamare un modello.
3. **Sicurezza.** Il testo di un messaggio viene analizzato e interpretato, mai eseguito
   (principio delle schede 1 e 11 del documento *Reference*).

Stato: prototipo esercitato in simulazione (macro-fase 1) e in un pilot con tre lettori LLM.
Nulla è ammesso. Il linguaggio copre quattro famiglie di PRJ-001: F1, F6, F7, F8.

## 2. Architettura

Tre oggetti e un programma:

| Oggetto | Chi lo scrive | Chi lo legge | Dove |
|---|---|---|---|
| Glossario | Il laboratorio, una volta per versione | Ogni membro, all'inizio del contesto (in cache) | `mvl/glossary.py` |
| Dati del compito | La suite del compito | Tutti i membri (vista pubblica) | `refs_for()` in `mvl/formats.py` |
| Messaggio | Il membro che ha risolto | Gli altri membri e il checker | Testo, una dichiarazione per riga |
| Checker | — | — | `mvl/codec.py` |

Il checker riceve messaggio, glossario e dati del compito. Restituisce per ogni riga una di
quattro categorie: `ok`, `dimension`, `mismatch`, `language`.

```
testo ──► preprocesso lessicale ──► ast.parse (solo sintassi Python delle espressioni)
                                         │
                                         ▼
          interprete a whitelist (Interp) ── grandezze con vettore delle dimensioni
                                         │
                     glossario compilato ┤ dati del compito (@obj) ┤ etichette precedenti (@label)
                                         ▼
                          confronti con tolleranza ──► ok | dimension | mismatch | language
```

## 3. Modello delle grandezze: le unità come vettori

### 3.1 Dimensioni di base

Ogni grandezza è una coppia **(valore in SI, vettore delle dimensioni)**. Il vettore ha sei
componenti intere, una per dimensione di base:

| Indice | Simbolo | Significato |
|---|---|---|
| 0 | L | lunghezza (m) |
| 1 | M | massa (kg) |
| 2 | T | tempo (s) |
| 3 | K | temperatura (K) |
| 4 | CO2 | massa di CO2 equivalente (kg CO2e), dimensione propria |
| 5 | MONEY | denaro |

Esempio: kg CO2/kWh ha scala 1/3,6·10⁶ e vettore (−2, −1, 2, 0, 1, 0), perché
kWh = 3,6·10⁶ kg·m²·s⁻².

### 3.2 Unità riconosciute

`1, m, nm, kg, s, h, day, yr, K, J, eV, kWh, Wh, W, kgCO2, EUR, cu`.
- `yr` vale 8760 h (anno convenzionale, senza bisestili).
- `cu` è l'unità di costo astratta della famiglia F8.

Le unità composte si scrivono con `*`, `/` ed esponenti interi `^n`. Esempi: `kgCO2/kWh`,
`K*day/yr`, `eV*nm^2`. Ogni `/` inverte solo il fattore che lo segue: `a/b*c` significa a·c/b.

### 3.3 Regole algebriche

| Operazione | Regola sui vettori | Se violata |
|---|---|---|
| a + b, a − b, confronto | d(a) = d(b) | `dimension` |
| a · b | d = d(a) + d(b) | — |
| a / b | d = d(a) − d(b) | — |
| a ** n | n adimensionale; se d(a) ≠ 0, n intero; d = n·d(a) | `dimension` |
| sqrt(a) | componenti di d(a) pari; d = d(a)/2 | `dimension` |
| log(a), exp(a) | d(a) = 0 | `dimension` |

Il controllo dimensionale funziona come un **bit di parità**: un'unità scambiata o una formula
alterata in modo non omogeneo produce una somma tra vettori diversi e viene rifiutata.

## 4. Lessico

| Elemento | Forma | Esempio | Note |
|---|---|---|---|
| Letterale con unità | `numero[unità]` | `612.3[nm]` | Le parentesi quadre sono il separatore (principio delle pause del Morse) |
| Letterale adimensionale | `numero` | `0.9000`, `3` | Conserva i decimali scritti, da cui la tolleranza |
| Notazione scientifica | `numero e esponente` | `2.48e0` | Accettata; non dà tolleranza di arrotondamento (vedi P-A6) |
| Voce del glossario | `NOME(argomenti)` | `HP(Q=@Q, @S1)` | Maiuscole per convenzione |
| Riferimento a oggetto | `@nome` | `@CdSe`, `@task` | Tutti i campi di un oggetto dei dati del compito |
| Riferimento a campo | `@nome.campo` | `@O3.dH` | Un campo solo |
| Riferimento a etichetta | `@etichetta` | `@n_D1` | Il valore dichiarato da una riga precedente |
| Costanti | nome | `hc`, `ke`, `hb2m`, `kB`, `pi` | Definite nel glossario |
| Funzioni | `sqrt`, `log`, `exp` | | Solo queste |
| Operatori | `+ - * / **`, segno | | Nessun altro |
| Confronti | ` = `, `==`, `<=`, `>=` | | ` = ` richiede gli spazi |
| Frase breve | `!CODICE`, `?CODICE` | `!A1`, `?Z1` | `!` per assunzioni e tesi, `?` per il falsificatore |

## 5. Grammatica

```ebnf
messaggio      = { riga "\n" } ;
riga           = vuota | testo_libero | scelta | frasi | dichiarazioni ;
testo_libero   = '"' , { carattere } ;                    (* non controllato *)
scelta         = "pick:" , { " " , identificatore } ;     (* non controllato *)
frasi          = ( "!" | "?" ) , codice , { " " , ( "!" | "?" ) , codice } ;
dichiarazioni  = [ etichetta , ": " ] , dichiarazione , { "; " , dichiarazione } ;
etichetta      = lettera , { lettera | cifra | "_" } ;
dichiarazione  = espressione , confronto , espressione , { confronto , espressione } ;
confronto      = " = " | " == " | " <= " | " >= " ;
espressione    = termine , { ( "+" | "-" ) , termine } ;
termine        = fattore , { ( "*" | "/" ) , fattore } ;
fattore        = [ "-" | "+" ] , primario , [ "**" , fattore ] ;
primario       = letterale | riferimento | nome | chiamata | "(" , espressione , ")" ;
letterale      = numero , [ "[" , unità , "]" ] ;
riferimento    = "@" , identificatore , [ "." , identificatore ] ;
chiamata       = nome , "(" , [ argomenti ] , ")" ;
argomenti      = { riferimento , ", " } , { identificatore , "=" , espressione , [ ", " ] } ;
```

Gli argomenti per nome si scrivono **senza spazi** intorno a `=` (`R=3.1[nm]`). Le dichiarazioni
si scrivono **con** gli spazi (` = `). È questo che le distingue (vedi P-A4).

Realizzazione: un preprocesso con espressioni regolari trasforma `n[u]` in `__q("n","u")`,
i numeri nudi in `__q("n","1")` e `@x` in `__r("x")`. Poi `ast.parse(mode="eval")` produce
l'albero, che l'interprete visita con una whitelist.

## 6. Semantica

### 6.1 Valutazione

- Ogni nodo produce una grandezza `Q`, oppure un **oggetto** (un dizionario di grandezze) per
  `@obj`.
- Un nome si cerca nell'ordine: parametri della voce in corso, costanti del glossario, `pi`.
  Altrimenti l'esito è `language`.
- Qualsiasi altro costrutto Python (attributi, lambda, indicizzazione, stringhe come valori,
  chiamate non in elenco) produce `language`.

### 6.2 Applicazione di una voce `NOME(...)`

1. Ogni argomento posizionale deve essere un oggetto. I suoi campi il cui nome coincide con un
   parametro della voce vengono copiati; gli altri sono ignorati.
2. Gli argomenti per nome sovrascrivono. Un nome che non è un parametro produce `language`.
3. Un parametro mancante produce `language`.
4. Ogni parametro deve avere il vettore dichiarato, altrimenti `dimension`.
5. Si valuta la formula della voce con i parametri come ambiente.

### 6.3 Confronti e tolleranza

Per ogni coppia adiacente (a, b) di una catena `x = v == y <= z`:
- i vettori devono coincidere, altrimenti `dimension`;
- la tolleranza è `t = max(t_lett(a), t_lett(b), 2·10⁻⁴·max(|a|, |b|))`, dove
  `t_lett = (0,5 + 10⁻⁹)·10^(−decimali)·scala dell'unità` per un letterale (anche con segno);
- `=` e `==` richiedono `|a − b| ≤ t`; `<=` richiede `a ≤ b + t`; `>=` richiede `a ≥ b − t`.
- Divisione per zero, overflow ed errori di dominio danno `mismatch`.

### 6.4 Etichette citabili

Una riga `etichetta: espr = valore` rende `@etichetta` uguale al **valore dichiarato** (non a
quello ricalcolato) per le righe successive. In questo modo un valore sbagliato si propaga e
viene segnalato anche dove è usato. Il valore dichiarato è il primo letterale a destra di ` = `,
con il segno.

Regole (ondata 1): un'etichetta non può avere il nome di un oggetto dei dati del compito né
essere definita due volte (`language`). Lacune note (P-B17): una riga con solo `<=`/`>=` non dà
valore alla sua etichetta; il valore legato è quello dichiarato, non quello ricalcolato (§10.D).

### 6.5 Modo stretto, famiglia e decisione

- `strict_refs=True`: un parametro che corrisponde a un campo dei dati del compito deve essere
  citato (`@obj`, `@obj.campo`), non scritto come numero. È il modo usato per i messaggi S2.
- `family="F7"`: le frasi-tesi (`!C1`, `!C6`, `!C7`, `!C8`) devono essere della famiglia del
  compito. Gli identificatori della riga `pick:` devono essere nomi validi.
- La riga `pick:` e i valori finali sono verificati da `mvl/decision.py`, che li passa al
  verificatore della suite (lato verificatore: nulla di questo viene servito ai membri).
- Il testo libero (`"...`) e il significato delle assunzioni (`!A1`, `!A2`, `?Z1`) restano non
  controllati.

## 7. Glossario

### 7.1 Formato di una voce

```
NOME(param[unità], ...)[unità_uscita] = formula | descrizione
```

Esempio:

```
BRUS(R[nm],Eg[eV],me,mh,eps)[eV] = Eg + hb2m*pi**2/R**2*(1/me + 1/mh) - 1.786*ke/(eps*R) | Brus model...
```

Al caricamento ogni formula viene valutata su valori di prova (0,37 con le unità dichiarate). Il
vettore risultante deve coincidere con quello dell'unità di uscita; altrimenti il glossario è
rifiutato.

**Dipendenze.** Una voce le cui righe scrivono un'altra voce la porta con sé nel glossario
(`DEPENDS = {"BRUS": ["PHOTON"]}`), insieme alle costanti che usa.

### 7.2 Voci attuali

| Voce | Dominio | Formula | Uscita | Famiglia |
|---|---|---|---|---|
| PHOTON(lam[nm]) | fisica | hc/λ | eV | F6 |
| BRUS(R[nm], Eg[eV], me[1], mh[1], eps[1]) | fisica dello stato solido, nanotecnologia | modello di Brus | eV | F6 |
| HEAT(H0[W/K], dHs[W/K], HDD[K·day/yr]) | fisica degli edifici | (H₀ − ΣΔH)·HDD·24 h/d | kWh/yr | F1 |
| BOILER(Q[kWh/yr], eff[1], ef[kgCO2/kWh]) | energia, emissioni | Q/η·ef | kgCO2/yr | F1 |
| HP(Q[kWh/yr], cop[1], ef[kgCO2/kWh]) | energia, emissioni | Q/COP·ef | kgCO2/yr | F1 |
| EMB(N[1], emb_node[kgCO2], emb_gw[kgCO2]) | analisi del ciclo di vita | N·e_node + e_gw | kgCO2 | F7 |
| NET(s[1], Q[kWh/yr], ef_q[kgCO2/kWh], N[1], p_node[W], p_gw[W], ef_el[kgCO2/kWh]) | ciclo di vita, IoT | s·Q·ef_q − (N·p_node + p_gw)·8760 h/yr·ef_el | kgCO2/yr | F7 |
| PAY(emb[kgCO2], net[kgCO2/yr]) | economia del carbonio | e/n | yr | F7 |
| LIFE(net[kgCO2/yr], L[yr], emb[kgCO2]) | economia del carbonio | n·L − e | kgCO2 | F7 |
| PS(p[1], K[1]) | affidabilità | 1 − (1 − p)^K | 1 | F8 |
| CR(p[1], c[cu], v[cu], K[1]) | affidabilità, costi | (c + v)·(1 − (1 − p)^K)/p | cu | F8 |
| ARRH(A[1/s], Ea[J], T[K]) | chimica | A·exp(−Ea/(k_B T)) | 1/s | nessuna (candidata di controllo) |
| LOGIST(r[1/yr], Kc[1], N0[1], t[yr]) | biologia | K/(1 + (K/N₀ − 1)·e^(−rt)) | 1 | nessuna (candidata di controllo) |

Costanti: `hb2m` = 0,0380998 eV·nm², `ke` = 1,439965 eV·nm, `hc` = 1239,84198 eV·nm,
`kB` = 1,380649·10⁻²³ J/K.

Frasi brevi: A1 e A2 (assunzioni), Z1 (falsificatore), C1, C6, C7, C8 (tesi per famiglia).

Il glossario completo usato da S2 costa 794 token (o200k). Quello per una sola famiglia costa
da 365 a 477 token.

### 7.3 Regola di ammissione di una brief

Una brief p entra nel glossario G solo se accorcia la descrizione totale su sessioni di messaggi
tenute da parte, contando il costo della sua definizione. È il criterio di estensione della
grammatica di `lab_specification_v0.3` §4.2, misurato in token:

L(p) + Σₖ Lₖ(G ∪ {p}) < Σₖ Lₖ(G)

Conteggio: L(p) e Lₖ sono token o200k; il glossario è contato **una volta per sessione** (8
messaggi), come se fosse nel prefisso del contesto; Lₖ è la somma dei token dei messaggi della
sessione k. Il criterio non usa i pesi di §8 (uscita 5, ingresso 1, cache): misura la lunghezza
della descrizione, non il costo. Il costo con cache è misurato a parte (sezione B di R1: 1
mittente + 6 lettori; uscita ×5, ingresso ×1; scrittura in cache ×1,25, lettura ×0,1).

**Cancello di verità (ondata 2).** Oltre al criterio MDL, una voce entra solo se supera
`oracle.validate` (§10.B, P-B9).

In R1 (sessioni di 8 messaggi) sono state ammesse 17 brief. Sono state respinte tutte le
abbreviazioni di parole, le due voci mai usate (ARRH, LOGIST), BOILER (rara) e C8.

## 8. Formati

Gli stessi fatti, presi da un compito reale, sono resi in sei formati (`mvl/formats.py`):

| Formato | Descrizione | Token rispetto a T (mediana) | Verificabile da codice |
|---|---|---|---|
| T | Prosa inglese | 1,00 | No |
| F | Notazione matematica Unicode, frasi in prosa | 0,75 | No |
| S1 | MVL, input scritti per esteso | 0,51 | Aritmetica sì; in modo stretto è rifiutato (§6.5) |
| S2 | MVL con citazioni `@obj`, `@label` | 0,35 (0,352 con cifra di guardia) | Sì, compresa la decisione |
| C | Prosa senza vocali interne (stenografia di caratteri) | 1,42 | No |
| M | Codice Morse | 5,82 | No |

Perché C e M sono stati misurati e scartati: verificano l'ipotesi "stenografia e Morse riducono i
caratteri, quindi i token". Con un tokenizzatore BPE è falso: le parole comuni sono già un token,
mentre una parola senza vocali o in punti e linee si spezza in molti frammenti. La compressione
utile di Morse e stenografia è un'altra, ed è quella adottata: codici brevi per ciò che è
frequente (le brief, ammesse da MDL) e citazioni invece di ripetizioni.

Esempio, lo stesso risultato F7 in S2:

```
e_D1: EMB(@D1) = 1178.0[kgCO2]
n_D1: NET(@D1, @task) = 27850.5[kgCO2/yr]
T_D1: PAY(emb=@e_D1, net=@n_D1) = 0.04[yr] <= @task.T_max
G_D1: LIFE(@D1, net=@n_D1, emb=@e_D1) = 138074[kgCO2]
pick: D2
!C7
!A1
!A2
?Z1
```

## 9. Garanzie di sicurezza

- Nessuna chiamata a `eval`/`exec`. `ast.parse` produce solo l'albero; l'interprete accetta
  solo costanti numeriche, nomi, operazioni binarie e unarie, chiamate a funzioni in elenco e
  confronti, e rifiuta ogni altro tipo di nodo.
- Nessun accesso ad attributi, nomi di sistema, file o rete. I nomi che contengono `__` sono
  riservati e danno `language`.
- **Fail-closed.** `check_statement` cattura ogni eccezione, compresi `RecursionError` e
  `MemoryError`, e la trasforma in `language`. Nessun input fa uscire un'eccezione dal checker.
- **Limiti espliciti** (`mvl/codec.py`): 1.000 caratteri per riga (`MAX_LINE_CHARS`), 512 nodi
  dell'albero per dichiarazione (`MAX_NODES`), 500 righe per messaggio (`MAX_LINES`). Il corpus
  R1 arriva al massimo a 159 caratteri, 113 nodi e 33 righe: i limiti hanno un margine di 6–15
  volte.
- I valori non finiti (letterali di 900 cifre, `exp(1e308)`) sono rifiutati: prima un valore
  infinito passava con tolleranza infinita.
- Batteria ostile di 16 input (`HOSTILE` in `tests/test_mvl.py`): 0 eccezioni, 16 rifiutati (R2).

## 10. Problemi rilevati

### 10.A Difetti trovati dai test e corretti

| # | Difetto | Come è emerso | Effetto | Correzione |
|---|---|---|---|---|
| P-A1 | Tolleranza minima assoluta di 10⁻¹² in unità SI | Test unitario, prima della prima esecuzione | Ogni errore su energie in eV passava (1 eV = 1,6·10⁻¹⁹ J) | Rimossa |
| P-A2 | Un valore dichiarato negativo perdeva la tolleranza di arrotondamento | Prima esecuzione: 8 + 12 falsi allarmi su 1.440 messaggi corretti | Falsi allarmi (F7, F8) | `_lit_tol` attraversa il segno |
| P-A3 | Un'etichetta con valore negativo non era citabile | Prima esecuzione | Errore `language` sulla riga che la citava | `claimed_value` legge il segno |
| P-A4 | BRUS scriveva PHOTON senza che PHOTON fosse nel glossario | Revisione dei risultati della sezione C | Glossario ammesso sottostimato; messaggi non decodificabili | Dipendenze tra voci (`DEPENDS`) |
| P-A5 | I numeri senza unità perdevano gli zeri finali (`0.9000` letto come `0.9`) | Analisi a posteriori degli errori non rilevati | Tolleranza 1.000 volte troppo larga sulle probabilità (F8) | Anche i numeri nudi passano da `__q` |
| P-A6 | Tolleranza di 0,6 unità dell'ultima cifra invece di 0,5 | Stessa analisi | Errori di una cifra al confine non rilevati (es. 0,33 → 0,34 anni) | Portata a 0,5 + 10⁻⁹ |
| P-A7 | Crash per ricorsione (ex P-B5) | Revisione | `1+1+…+1` (3.000 termini) fermava il checker | Limiti e cattura di ogni eccezione (§9) |
| P-A8 | `__q(1+1,"eV")` scritto a mano: `AttributeError` non catturato | Sonde della ondata 1 | Crash | Nomi con `__` riservati |
| P-A9 | Letterale di 900 cifre → `inf`, accettato con tolleranza infinita | Sonde della ondata 1 | Qualunque dichiarazione passava | Valori non finiti rifiutati |
| P-A10 | Etichetta uguale a un oggetto (ex P-B6). Le etichette F6 `t1`, `t2`… coincidevano con i bersagli in **tutte** le 630 righe F6 | Nuova regola `language` | Le righe successive leggevano l'etichetta invece del bersaglio | Collisione ed etichetta ripetuta danno `language`; etichette F6 rinominate `E_t1`… (costo token: +0,007 sulla mediana S2/T) |
| P-A11 | Fusione silenziosa di oggetti (ex P-B7) | Revisione | `HP(@S0, @S1, …)` prendeva `ef` dall'ultimo | `language`: "both @S0 and @S1 give parameter ef" |
| P-A12 | Deriva da arrotondamento lungo le catene (A2): i valori intermedi arrotondati a 1–4 decimali spostano il risultato finale oltre la tolleranza del verificatore della suite | Adattatore della decisione (ondata 4) | La suite rifiutava 56 su 720 messaggi S2 corretti (F7 27, F8 29) | Una cifra di guardia sui valori calcolati: 720 su 720 accettati, mediana S2/T da 0,345 a 0,352 |
| P-A13 | Con la cifra di guardia, S1 scriveva per esteso i valori intermedi senza la cifra in più | Prima esecuzione di R2 (E-R2-11 mancata: 334 falsi allarmi in F1, F6, F7) | Il passo successivo era ricalcolato da un numero diverso da quello dichiarato | `arg()` aggiunge la guardia agli input citati per etichetta; seconda esecuzione: 113 falsi allarmi, tutti F6, come previsto |

Dopo le correzioni (R1, terza esecuzione): 0 falsi allarmi su 1.440. Rilevati 1.440 su 1.440 valori
alterati del 2–10 %, 1.440 su 1.440 unità scambiate, 1.440 su 1.440 nomi di voce scambiati.

### 10.B Problemi chiusi o ridotti dalle ondate 1–4 (R2)

| # | Problema | Intervento | Esito misurato in R2 |
|---|---|---|---|
| P-B1 | In S1 gli input non sono legati ai dati del compito | **Citazione obbligatoria** (`strict_refs=True`): un parametro che è un campo dei dati del compito non può essere scritto come letterale | S1 in modo stretto: 720 su 720 segnalati, tutti `language`. S2 pulito: 0 su 720 segnalati |
| P-B2 | Coerenza non è correttezza (`pick:` e tesi non verificate) | (1) le frasi-tesi sono legate alla famiglia (`!C6` in un messaggio F7 è `language`); (2) `mvl/decision.py` ricostruisce la risposta dal messaggio e la passa al `verify` della suite, che conosce i dati nascosti | Scelta sostituita con un'altra valida non ottima: il checker da solo non ne vede nessuna su 540, checker + suite le rifiutano 540 su 540 |
| P-B5, P-B6, P-B7 | Crash, collisioni di nomi, fusione | Vedi P-A7, P-A10, P-A11 | Batteria ostile 0 crash; le sonde danno `language` |
| P-B9 | Il glossario non verifica la propria verità | **Cancello di ammissione** (`mvl/oracle.py`): ogni voce deve coincidere (10⁻⁹ relativo) con un'implementazione scritta a mano su 200 punti casuali e soddisfare proprietà metamorfiche (invarianti, limiti, monotonie). Una voce senza oracolo non è ammissibile | 13 su 13 voci pulite ammesse; 31 su 31 alterazioni respinte (12 al caricamento, 19 dal cancello) |
| P-B10 | (diagnosi corretta) La notazione scientifica non è tollerante, è **più severa**: `2.5e0` per 2,4797 è rifiutato. Il danno è il falso allarme, non l'accettazione | — | Aperto, bassa gravità; si risolve con la tolleranza in cifre significative |
| P-B11 | Regola degli spazi fragile | Il messaggio d'errore suggerisce gli spazi attorno a `=` | Ridotto |

Diagnostica: ogni `mismatch` riporta valore ricalcolato, valore dichiarato e tolleranza; ogni
errore di unità nei parametri riporta "expects X, got Y".

### 10.C Problemi aperti

| # | Problema | Prova | Gravità |
|---|---|---|---|
| P-B3 | La tolleranza relativa di 2·10⁻⁴ allarga le dichiarazioni dei valori grandi | `LIFE(...) = 138100[kgCO2]` passa per 138074; `0.90018` passa contro `0.9000` | Media. Studio in R2 (§10.D) |
| P-B4 | Precisione in decimali, non in cifre significative | 595 + 601 modifiche di `emb` e `net` in PAY non rilevate in R1 | Media |
| P-B8 | cu ed EUR hanno la stessa dimensione e scala | `CR(..., c=3.30[EUR], v=1.43[cu], ...)` passa | Bassa |
| P-B12 | Unità affini (°C), logaritmiche (dB), angoli non rappresentabili | — | Bassa |
| P-B13 | Dichiarazioni deboli: una riga con solo `<=` o `>=` non dà valore alla sua etichetta, e un vincolo è tollerante da entrambi i lati | Sonde | Bassa; serve una categoria "debole" e tolleranza da un solo lato per i vincoli |
| P-B14 | Nessuna versione del glossario nei messaggi: un lettore con un glossario diverso ricalcola formule diverse senza saperlo | — | Media in esercizio; serve hash/versione nell'intestazione |
| P-B15 | Deriva lungo le catene | Confermata (P-A12) | Ridotta dalla cifra di guardia; una tolleranza propagata la eliminerebbe |
| P-B16 | Zero e unità (sospetto di un revisore) | Sonde: `0[kgCO2]` conserva la dimensione, i confronti con zero funzionano | **Non è un problema** |
| P-B17 | Lacune nel legame delle etichette (vedi §6.4) | Confermate dalle sonde | Bassa |

### 10.D Studio della tolleranza (R2, solo misura, nulla adottato)

S1 senza citazione obbligatoria (gli input sono numeri spostabili); ogni input scritto spostato del
+2 % su 240 compiti (6.434 modifiche); falsi allarmi sui 720 messaggi puliti.

| Variante | Falsi allarmi su 720 | Modifiche rilevate |
|---|---|---|
| a. soglia relativa 2·10⁻⁴, etichetta = valore dichiarato (attuale) | 0 | 83,7 % |
| b. senza soglia | 27 (tutti F6) | 93,9 % |
| c. senza soglia, etichetta = valore ricalcolato (proposta di un revisore) | 27 (tutti F6) | 93,9 % |
| d. senza soglia, una cifra di guardia | 113 (tutti F6) | 98,7 % |

Letture:
- La soglia costa 10–15 punti di rilevamento.
- Legare l'etichetta al valore ricalcolato non cambia nulla qui: i falsi allarmi sono tutti nella
  prima (e unica) riga di F6, dove nessuna etichetta è citata. La previsione del revisore (≈ 0
  falsi allarmi) non è confermata; neppure la mia (più falsi allarmi di b).
- I falsi allarmi F6 sono strutturali: il raggio è una risposta arrotondata a 4 decimali, quindi
  `BRUS(R) == PHOTON(lam)` è esatta solo a circa 10⁻⁵ eV, e una dichiarazione più precisa (cifra
  di guardia) lo rende visibile. Serve una tolleranza propagata dall'arrotondamento degli input
  (|∂f/∂x|·½·10⁻ᵈ), non una costante.
- Prossimo passo: un documento di progetto della tolleranza (cifre significative, propagazione a
  intervalli, categoria debole, vincoli unilaterali), misurato con questo stesso banco prima di
  essere adottato.

### 10.E Limiti di ciò che è stato misurato

- **Nessun LLM ha scritto MVL.** Il pilot ha misurato solo la lettura (tre lettori Sonnet, 12
  messaggi, errori dell'8 %). La capacità di un modello di produrre messaggi validi, e il costo
  dei tentativi falliti, sono sconosciuti.
- **Il pilot ha potenza bassa.** 12 messaggi e 6 errori per lettore: con 6/6 rilevati
  l'intervallo di confidenza al 95 % sul tasso di rilevamento va da circa 54 % a 100 %. Non
  distingue i formati; dice solo che la lettura non è impossibile.
- **Denominatori diversi.** I tassi di rilevamento di valori, unità e voci hanno per denominatore
  le dichiarazioni (una alterazione per messaggio, 720 per formato). Quello degli input ha per
  denominatore gli input alterabili: in S1 i letterali (719), in S2 i riferimenti scambiabili con
  un oggetto compatibile (540 in R1, 524 in R2); i messaggi senza un candidato sono esclusi. I
  numeri non sono quindi confrontabili tra righe. Mancano curve di potenza (rilevamento in
  funzione dell'ampiezza dell'alterazione): R1 e R2 usano un solo livello (2–10 % e +2 %).
- **"Vettoriale" vale oggi solo per le unità.** Il linguaggio non ha tipi vettore o matrice, né
  operatori su collezioni. Le famiglie con molte opzioni (F7) ripetono una riga per opzione.
- **Token stimati con tokenizzatori pubblici** (cl100k, o200k), non con quello di Claude.
  Costo ed energia sono stimati come proporzionali ai token pesati.
- **Nessun effetto sui compiti risolti è misurato**: richiede la macro-fase 2 con il confronto
  preregistrato a parità di budget (K6).

## 11. Stato delle ondate e prossimi interventi

| Ondata | Contenuto | Stato |
|---|---|---|
| 1 | Checker fail-closed, limiti, diagnostica, collisioni e fusioni come `language` | Fatto (R2: E-R2-6) |
| 2 | Cancello di ammissione: oracolo indipendente + proprietà metamorfiche | Fatto (E-R2-5) |
| 3 | Citazione obbligatoria dei dati del compito (S2) | Fatto (E-R2-1, E-R2-2) |
| 4 | Tesi legate alla famiglia; decisione passata al verificatore della suite; cifra di guardia | Fatto (E-R2-1, E-R2-4) |
| 5 | Versione e hash del glossario nell'intestazione di ogni messaggio (P-B14) | Da fare |
| 6 | Progetto della tolleranza: cifre significative, propagazione, categoria debole, vincoli unilaterali (P-B3, P-B4, P-B10, P-B13, P-B15). Prima misurato sul banco di §10.D | Da fare |
| 7 | Operatori su collezioni (`sum`, `prod`, `ARGMAX`), solo se la regola MDL li ammette | Da fare |
| 8 | Pilot di scrittura: membri che producono MVL; tasso di messaggi validi, costo dei tentativi, potenza adeguata | Da fare; alcuni revisori lo vogliono prima della 6 |
