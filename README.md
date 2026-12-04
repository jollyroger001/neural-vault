# Neural Vault

**Neural Vault** is an Intelligent Document Management System (IDMS) that turns static documents into structured, searchable data through a no-code/low-code workflow with AI.

## Overview
The system is designed for documents such as PDFs, contracts, invoices, and technical reports. It combines an authenticated **Softr** portal, **Airtable**, and an **LLM integration** for OCR and semantic extraction.

## Problem & Solution
Opening files one at a time, searching for information, and re-entering it manually creates repetitive "grey work." Neural Vault aims to reduce that work by turning passive file storage into active document extraction.

## Architecture & Workflow
### System Architecture Diagram

```mermaid
flowchart LR
    A[User / Client<br/>Softr Portal] -->|1. Upload PDF / Doc| B[(Airtable<br/>Relational DB)]
    B -->|2. Webhook / Trigger| C{LLM Engine<br/>OCR & Semantic Parser}
    C -->|3. Extract Entities & Metadata| D[Structured JSON Output]
    D -->|4. Write Back & Validate| B
    B -->|5. Live Dashboard View| A
```

### Concrete Example: Input → Structured Output

**Sample Input:** Unstructured vendor invoice or service contract (`Contract_AlphaCorp_2026.pdf`, 14 pages).

**Extracted Output (Airtable Record / JSON Payload):**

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

### Components
- **Front-end — Softr:** Authenticated portal for document upload and dynamic viewing.
- **Back-end and database — Airtable:** Relational database for files, metadata, status, and extracted fields.
- **Intelligence layer — LLM integration:** OCR and semantic extraction of key information upon upload.

### Workflow
`Document Upload (Softr)` → `Storage & Validation (Airtable)` → `AI Extraction & Parsing (LLM)` → `Structured Output`

A user uploads a document through Softr. The document is stored and validated in Airtable. The LLM integration performs OCR and parses key information, returning structured output. See [`docs/architecture.md`](docs/architecture.md) for the data-flow description.

### Interface & Database Preview

**1. Authenticated User Portal & Semantic Search (Softr)**
![Softr Portal](https://github.com/jollyroger001/neural-vault/blob/main/softr-portal.jpg?raw=true)

**2. Document Ingestion Modal (Softr)**
![Softr Upload Modal](https://github.com/jollyroger001/neural-vault/blob/main/softr-upload.jpg?raw=true)

**3. Relational Database & Native AI Extraction (Airtable)**
![Airtable Schema](https://github.com/jollyroger001/neural-vault/blob/main/airtable-schema.jpg?raw=true)

## Use Cases
Neural Vault is intended for teams handling recurring documents, including:
- Law firms
- Accounting and administrative offices
- Real estate agencies
- Operations teams

## Roadmap
Planned areas of development:
- Automated email ingestion
- Multi-model AI routing by document type
- Enhanced access and encryption governance
