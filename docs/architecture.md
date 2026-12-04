Neural Vault Architecture
Components
Softr provides the authenticated portal for document upload and dynamic viewing.
Airtable serves as the relational database for files, metadata, status, and extracted fields.
LLM integration performs OCR and semantic extraction of key information upon upload.
Data Flow
Document upload: A user submits a document through the Softr portal.
Storage and validation: The document and its related information enter the Airtable workflow for storage and validation.
AI extraction and parsing: The LLM integration processes the uploaded document using OCR and semantic extraction to identify key information.
Structured output: Extracted fields are represented as structured data in Airtable, where the system stores document status and extracted fields.
Dynamic viewing: Users view documents through the Softr portal.
User
  │
  ▼
Softr: authenticated upload
  │
  ▼
Airtable: storage and validation
  │
  ▼
LLM integration: OCR and semantic extraction
  │
  ▼
Airtable: structured extracted fields
  │
  ▼
Softr: dynamic viewing
Scope
This describes the planned component roles and workflow at a high level. It does not specify implementation details beyond the listed system components and data flow.
