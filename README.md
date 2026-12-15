# Neural Vault

**Intelligent Document Management System (IDMS) — turn static documents into structured, searchable data.**

Neural Vault takes PDFs, contracts, invoices and technical reports, extracts their key information with AI, and stores it as structured data you can search, filter and query — instead of opening files one at a time.

Built with **Softr** (authenticated portal) + **Airtable** (relational database) + **LLM** (OCR and semantic extraction, JSON output).

> Status: working prototype, in use with real documents. This README describes what the system does today. No invented metrics, no fake demo data.

## What it does

1. **Upload** a document through the authenticated Softr portal.
2. **Store and validate** it in Airtable, with metadata, status and category.
3. **Extract with AI** — the LLM reads the document (OCR + semantic extraction) and returns structured fields.
4. **Search and view** the structured record in the portal, filtered by category: Contratti, Fatture, Legale, Marketing.

## Architecture

```
Upload (Softr) → Storage & validation (Airtable)
  → AI extraction, OCR + semantic parsing (LLM)
  → Structured JSON → Airtable record → Live view (Softr)
```

| Component | Role |
|---|---|
| Softr | Authenticated portal: upload, search, dynamic viewing |
| Airtable | Relational database: files, metadata, status, extracted fields |
| LLM | OCR and semantic extraction on upload, structured JSON output |

Full data flow: [`docs/architecture.md`](docs/architecture.md)

## Example: input → structured output

**Input:** unstructured vendor invoice or service contract, e.g. `Contract_AlphaCorp_2026.pdf`, 14 pages.

**Output (Airtable record / JSON):**

```json
{
  "document_id": "NV-2026-084",
  "document_type": "Service Agreement",
  "counterparty": "AlphaCorp S.r.l.",
  "effective_date": "2026-05-01",
  "expiration_date": "2027-04-30",
  "total_value_eur": 18500.00,
  "renewal_clause": "Auto-renewal (60-day notice)",
  "compliance_flags": ["SLA penalty clause detected on p. 9"],
  "extraction_status": "Validated"
}
```

## Screenshots

Cleaned crops of the real system — no mockups, no fake data. Personal details are redacted in the screenshots.

**1. Portal — document list, filtered by category**

![Softr portal, document list](assets/softr-portal-clean.png)

**2. Upload — add a new record**

![Softr upload form](assets/softr-upload-clean.png)

**3. Database — Airtable schema: Nome Documento, Sintesi IA, File Originale, Categoria**

![Airtable schema](assets/airtable-schema-clean.png)

## Data model

| Field | Type | Notes |
|---|---|---|
| Nome Documento | Text | Document name |
| Sintesi IA | AI / Long text | LLM summary and extracted parties, dates, values |
| File Originale | Attachment | Original PDF / document |
| Categoria | Single select | Contratti, Fatture, Legale, Marketing |

## Who it is for

Teams handling recurring documents: law firms, accounting and administrative offices, real estate agencies, operations teams.

## What is still to improve

These are honest next steps, not done yet:

- **Screenshots:** take fresh ones with complete records only — the current ones still show two empty rows ("Source fields are empty") and a generic "Logo" placeholder in the portal.
- **Branding:** replace the generic Softr "Logo" with a Neural Vault logo, and remove the "Made with Softr" footer where possible.
- **Roadmap:** automated email ingestion; multi-model AI routing by document type; enhanced access and encryption governance.
- **Validation:** add a short validation checklist for extracted fields before a record is marked "Validated".

## How to use it

1. Open the Softr portal and sign in.
2. Click **Add record**, choose a Categoria, upload the File Originale, give it a Nome Documento.
3. Wait for the Sintesi IA to be generated, check it against the original, then use search and category filters to find it later.

---
Built by Alessandro Paparo — AI Automation & Process Analyst.
