# Neural Vault

**Intelligent Document Management System (IDMS) — turn static documents into structured, searchable data.**

Neural Vault takes PDFs, contracts, invoices and technical reports, extracts their key information with AI, and stores it as structured data you can search, filter and query — instead of opening files one at a time.

Built with **Softr** (authenticated portal) + **Airtable** (relational database) + **LLM** (OCR and semantic extraction, JSON output).

> Status: working prototype, in use with real documents. This README describes what the system does today. No invented metrics, no fake demo data; the worked example below is explicitly illustrative.

## What it does

1. **Upload** — you add a document (PDF, contract, invoice, technical report) through the authenticated Softr portal.
2. **Extract** — the LLM reads it (OCR + semantic extraction) and returns structured JSON: document type, counterparty, dates, amounts, key clauses.
3. **Store** — the record lands in Airtable, linked to the original file.
4. **Search** — you filter by type, counterparty, deadline or amount, without opening a single PDF.

## Architecture

| Layer | Tool | Role |
|---|---|---|
| Front-end | Softr | Authenticated portal: upload, browse, search |
| Extraction | LLM (OCR + semantic) | Reads the document, returns strict JSON |
| Database | Airtable | Relational store: records, fields, views, filters |

Flow: `Upload (Softr) → OCR + LLM extraction (JSON) → Airtable record → search / filter (Softr)`

## Example: input → structured output (illustrative)

The following is an illustrative example of the extraction format, not a real document from the system.

**Input:** `Contract_AlphaCorp_2026.pdf` — a 14-page supply agreement.

**Extracted JSON (abridged):**

```json
{
  "effective_date": "2026-01-15",
  "expiration_date": "2027-01-14",
  "total_value_eur": 48000,
  "renewal_clause": "automatic renewal, 90-day notice",
  "compliance_flags": [],
  "extraction_status": "completed"
}
```

**Result:** the contract is now a row in Airtable. *"Which contracts expire in the next 90 days?"* is a filter, not an afternoon of reading PDFs.

## Screenshots

![Neural Vault — Softr portal](assets/softr-portal-clean.png)
*The authenticated Softr portal: document archive with extracted metadata.*

![Neural Vault — upload](assets/document-detail-clean.png)
*Uploading a document for AI extraction.*

![Neural Vault — Airtable database](assets/airtable-db-clean.png)
*The Airtable database: structured records linked to their source files.*

## Data model (extracted fields)

| Field | Type | Purpose |
|---|---|---|
| `Nome Documento` | Single line text | Document name |
| `Tipo Documento` | Single select | Contract / invoice / report / other |
| `Stato Estrazione` | Single select | Extraction status |
| `File` | Attachment | Original document, for traceability |

## Design decisions

- **Strict JSON schema.** The LLM must return typed fields, not free text — that's what makes the output queryable instead of just summarised.
- **Source traceability.** Every record links back to the original file; extracted data without provenance is just a rumour.
- **No-code front-end, AI core.** Softr + Airtable keep the system maintainable by one person; the LLM does the part that actually needs intelligence.

## Who it's for

Small teams and professionals drowning in contracts, invoices and reports who need answers from their documents without hiring someone to read them all — or building a custom DMS.

## What I'd still improve

- Screenshots still show empty rows from test uploads — clean demo data would present better.
- Portal branding is still default Softr styling; custom theme pending.
- Deadline alerts ("contract X expires in 30 days") — currently you have to go looking.
- Batch upload for onboarding an existing archive.
- Confidence-based review queue for uncertain extractions.

## How to use it

The portal is authenticated and no public demo link is published in this repository. For authorized users:

1. Log in to the Softr portal.
2. Upload a document (PDF, contract, invoice, report).
3. Wait for the extraction to complete and check the structured record.
4. Search and filter the archive by type, counterparty, date or amount; open the record to reach the original file.

## Repository contents

- `assets/` — screenshots used in this README
- `docs/` — project documentation
- `LICENSE` — MIT license for this repository's own material; see below

## License

This repository's own material is available under the MIT license in `LICENSE`. Softr, Airtable and any LLM provider remain subject to their own terms, and documents or data processed with the system are not covered by this license.

---

*Built by Alessandro Paparo — AI Automation & process analysis.*
