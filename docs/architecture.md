# Neural Vault — architettura e decisioni

Progetto portfolio/studio (dicembre 2026), chiuso come prodotto commerciale dopo un'analisi di mercato: agenti AI generalisti, Paperless-ngx, gestionali di fatturazione italiani e app consumer coprono già questo spazio, spesso gratis e meglio. Qui resta documentata l'architettura della demo locale presentata nella repo.

## Componenti

| Componente | Ruolo |
| --- | --- |
| `index.html` | Demo completa in un file: UI, estrazione a regole nel browser, archivio in `localStorage`, audit log concatenato, export/import |
| `extractor.py` | Stesso motore di estrazione in Python (regole deterministiche; interfaccia Ollama opzionale su localhost, non attiva nella demo) |
| `tests/` | Regressioni sui difetti trovati in audit (Python + funzioni pure JS) |
| `avvia.sh` | Server statico solo su `127.0.0.1:8765` — la demo non è raggiungibile dalla rete locale |

Fase precedente (in pausa, non presentata come attiva): portale Softr + base Airtable. Ferma per quota API gratuita esaurita; nessuno screenshot o dato di quella fase è necessario per capire la demo locale.

## Decisioni

- **L'estrazione propone, una persona valida.** Ogni record nasce `da controllare` con `review_reasons` espliciti; la validazione è un atto umano registrato, non un default.
- **Regole deterministiche prima dell'AI.** Date per etichetta, importo vicino a "totale da pagare", formati italiani: comportamenti prevedibili e testabili. Un LLM locale (Ollama) è un'interfaccia opzionale, mai la fonte di verità.
- **Audit concatenato, dichiarato per quello che è.** Impronta legata alla voce precedente: evidenza di manomissione, non firma crittografica.
- **Nessun dato lascia il computer.** Niente rete nella demo, server solo su localhost, ruoli simulati dichiarati come tali.
- **Sicurezza locale trattata sul serio anche in una demo**: escaping anti-XSS, neutralizzazione CSV injection, Viewer in sola lettura, conferma prima di sostituire l'archivio, duplicati riconosciuti, backup ripristinabile con validazione.

## Limiti

PDF non letti (solo testo incollato o `.txt`/`.md`), niente OCR/notifiche/sincronizzazione/app mobile, autenticazione non reale (ruoli simulati), persistenza in `localStorage`. Sono limiti dichiarati, coerenti con la chiusura come prodotto.
