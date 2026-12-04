# Neural Vault

**Neural Vault** is an Intelligent Document Management System (IDMS) that turns static documents into structured, searchable data through a no-code/low-code workflow with AI.

## Overview
The system is designed for documents such as PDFs, contracts, invoices, and technical reports. It combines an authenticated **Softr** portal, **Airtable**, and an **LLM integration** for OCR and semantic extraction.

## Problem & Solution
Opening files one at a time, searching for information, and re-entering it manually creates repetitive "grey work." Neural Vault aims to reduce that work by turning passive file storage into active document extraction.

## Architecture & Workflow

### Components
- **Front-end — Softr:** Authenticated portal for document upload and dynamic viewing.
- **Back-end and database — Airtable:** Relational database for files, metadata, status, and extracted fields.
- **Intelligence layer — LLM integration:** OCR and semantic extraction of key information upon upload.

### Workflow
`Document Upload (Softr)` → `Storage & Validation (Airtable)` → `AI Extraction & Parsing (LLM)` → `Structured Output`

A user uploads a document through Softr. The document is stored and validated in Airtable. The LLM integration performs OCR and parses key information, returning structured output. See [`docs/architecture.md`](docs/architecture.md) for the data-flow description.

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
