# Neural Vault

**Progetto portfolio / studio: un archivio documenti locale che dichiara i propri dubbi invece di nasconderli.**

Neural Vault estrae da un testo incollato (fattura, contratto, bolletta) i campi che contano — controparte, data documento, scadenza, importo, categoria — con regole deterministiche in italiano, e ogni record nasce **"da controllare"** con i motivi concreti per cui va guardato (`review_reasons`: scadenza non trovata, importo ambiguo, categoria incerta…). Una persona valida o corregge; ogni correzione resta nell'audit log locale con impronta concatenata alla voce precedente.

> **Stato onesto (dicembre 2026):** è un pezzo da portfolio e uno studio su responsabilità, scadenze e audit locale — **non un prodotto commerciale**. Come prodotto generalista è stato chiuso consapevolmente: agenti AI generalisti, Paperless-ngx, i gestionali di fatturazione italiani e le app per bollette fanno già questo lavoro, spesso gratis e meglio (vedi [Alternative esistenti](#alternative-esistenti-perché-non-è-un-prodotto)). Qui resta la prova di come ragiono su incertezza, validazione umana e sicurezza locale.

![Flusso di responsabilità: estrazione, dubbi dichiarati, validazione umana, audit](assets/flusso-responsabilita.svg)

*Immagine illustrativa (diagramma), non uno screenshot. I dati negli esempi sono finti e dichiarati.*

![Interfaccia della demo locale, ricostruzione illustrativa](assets/interfaccia-demo.svg)

*Ricostruzione illustrativa dell'interfaccia della demo (`index.html`), con dati di esempio finti. Non è uno screenshot.*

## Cosa dimostra

- **Estrazione deterministica italiana**: date riconosciute per etichetta ("scadenza", "data documento" — una sola data etichettata "scadenza" non finisce più nella data documento), date impossibili scartate (31/02), importo scelto vicino a "totale da pagare" invece del primo trovato, formati `1.250,50` / `1.250` / `99.90` gestiti.
- **Incertezza dichiarata**: se un campo non si trova, il record lo dice (`review_reasons`) invece di inventarlo. Pulsante **Correggi** per controparte/scadenza/importo, con vecchia → nuova nell'audit.
- **Audit locale concatenato**: ogni azione è registrata con ora, ruolo e impronta legata alla voce precedente; manomettere una voce rompe la catena. È *evidenza di manomissione*, non una firma crittografica — dichiarato anche in pagina.
- **Sicurezza locale**: escaping di tutto il testo utente (niente XSS memorizzato), CSV injection neutralizzata in export, ruolo Viewer in sola lettura, conferma prima di sostituire l'archivio, riconoscimento duplicati, backup JSON importabile/ripristinabile con validazione, server solo su `127.0.0.1`.
- **Test di regressione** sui difetti reali trovati in audit (vedi sotto).

## Limiti dichiarati

- **I PDF non vengono letti**: la demo lavora su testo incollato o file `.txt`/`.md`. Niente OCR, niente app mobile, niente notifiche, niente sincronizzazione.
- **Demo locale**: dati in `localStorage` del browser; ruoli *simulati* (admin/editor/viewer), non autenticazione vera.
- **Ollama non attivo nella demo**: `extractor.py` ha un'interfaccia opzionale verso Ollama su localhost (modello predefinito `qwen3:14b`, sovrascrivibile con `NV_OLLAMA_MODEL`), ma il percorso a regole è quello testato.
- **Softr/Airtable in pausa**: una prima fase del progetto usava un portale Softr + base Airtable; è ferma (quota API gratuita esaurita) e non è la versione presentata qui. Gli screenshot di quella fase, se presenti nella repo, sono materiale storico.
- Nessun utente reale, nessuna metrica d'uso, nessun pitch: i numeri in pagina sono solo i documenti di esempio finti.

## Alternative esistenti (perché non è un prodotto)

Un'analisi di mercato fatta a dicembre 2026 ha chiuso il progetto come prodotto:

- **Agenti AI generalisti** (ChatGPT, Claude, Gemini, NotebookLM): leggono PDF veri e rispondono in secondi, gratis o già pagati.
- **Paperless-ngx**: gratis, open source, self-hosted, con OCR e campi personalizzati — batte Neural Vault perfino sul terreno "locale e privato".
- **Fatturazione italiana** (Aruba, Fatture in Cloud): scadenzario incluso in strumenti obbligatori per legge, a pochi euro l'anno; nelle fatture elettroniche XML scadenza e importo sono già dati certi.
- **App consumer** (es. Scadenzia, Smemorino): OCR della bolletta sul telefono e promemoria veri, gratis o ~1 €.

La differenza che restava — registro persistente con validazione umana e audit delle correzioni, in italiano, senza cloud — è reale ma di nicchia stretta e difficile da raggiungere senza budget. Da qui la scelta: portfolio, non prodotto.

## Avvio locale

Nessuna installazione, nessuna rete:

```sh
./avvia.sh          # serve la demo su http://127.0.0.1:8765 (solo localhost)
```

oppure apri direttamente `index.html` nel browser. Su Windows: `AVVIA_NEURAL_VAULT.bat`.

Incolla il testo di un documento (o carica un `.txt`/`.md`), premi **Estrai e archivia**, poi valida o correggi il record. **Ricarica esempi** ripristina i documenti finti di esempio (chiede conferma: sostituisce l'archivio).

## Test

```sh
python3 tests/test_extractor.py   # OK 9 test (estrazione Python)
node tests/test_index_js.mjs      # OK 10 assert (funzioni pure in index.html)
```

I test coprono le regressioni dei difetti trovati in audit: scadenza persa, importo imponibile scambiato per totale, `€ 1.250` letto come 1,25, XSS via titolo, scadenza "oggi" già scaduta, CSV injection, duplicati.

## Struttura

```
index.html                  demo locale completa (UI + estrazione a regole, un file)
extractor.py                motore di estrazione Python (regole + Ollama opzionale)
avvia.sh                    server solo su 127.0.0.1:8765
AVVIA_NEURAL_VAULT.bat      avvio su Windows
tests/test_extractor.py     test del motore Python
tests/test_index_js.mjs     test delle funzioni pure inline in index.html
docs/architecture.md        architettura e decisioni
docs/schema-dati.md         schema dati del record documento
assets/                     immagini illustrative (diagrammi SVG)
```

## English summary

Neural Vault is a **portfolio/study project**, not a commercial product: a local, single-file document archive that extracts counterparty, dates, deadline and amount from pasted Italian text with deterministic rules, flags what it could not determine (`review_reasons`), requires human validation, and keeps a hash-chained local audit log. PDFs are not read, roles are simulated, and existing tools (general AI agents, Paperless-ngx, Italian e-invoicing suites) already cover this space better — which is exactly why it was closed as a product and kept as evidence of work on accountability, deadlines and local security. Run `./avvia.sh` or open `index.html`; tests: `python3 tests/test_extractor.py`, `node tests/test_index_js.mjs`.

## Licenza

MIT — vedi [`LICENSE`](LICENSE), già presente in questa repository. Copre il materiale proprio della repo; eventuali servizi di terze parti (Softr, Airtable, provider LLM) restano soggetti ai loro termini, e i documenti/dati trattati non sono coperti dalla licenza.

---

*Progetto di Alessandro Paparo — analisi di processo e automazione.*
