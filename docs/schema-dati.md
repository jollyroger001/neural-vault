# Neural Vault — schema dati (demo locale)

Un record = un documento sorgente (testo) + la sua scheda strutturata. Nessun dato personale reale negli esempi: solo dati finti dichiarati.

| Campo | Tipo | Note |
| --- | --- | --- |
| `title` | testo | Titolo dato dall'utente o prima riga del testo |
| `category` | testo | Da elenco controllato: Fatture, Contratti, Legale, Marketing, Bollette, Assicurazioni, Altro |
| `counterparty` | testo | Controparte estratta; vuota se non trovata (mai inventata) |
| `document_date` | data ISO | Data del documento (emissione/decorrenza), distinta dalla scadenza |
| `deadline` | data ISO | Scadenza pagamento/rinnovo; base dei filtri "scaduti / entro 30 giorni" |
| `amount_eur` | numero | Importo totale scelto vicino a "totale da pagare"; `null` se assente |
| `status` | testo | `da controllare` → `validato` / `da rivedere` (vedi sotto) |
| `summary` | testo | Estratto del testo sorgente, ricercabile |
| `fingerprint` | testo | Impronta del testo normalizzato, per riconoscere duplicati |
| `review_reasons` | lista | Motivi concreti per cui il record va guardato (campo mancante, importo ambiguo, categoria incerta) |

## Stato documento

- `da controllare` — appena estratto: campi non ancora verificati contro l'originale. Nessun record nasce `validato`.
- `validato` — una persona ha confrontato i campi con il testo sorgente e li conferma; l'atto è nell'audit log.
- `da rivedere` — estrazione dubbia o incompleta: serve una seconda lettura.

Correggere controparte/scadenza/importo registra vecchia → nuova nell'audit log locale (ora, ruolo simulato, impronta concatenata alla voce precedente: evidenza di manomissione, non firma crittografica).
