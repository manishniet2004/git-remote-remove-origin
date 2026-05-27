# Data Architecture Model (`MODEL.md`)

## 1. Relational Database Schema Design
To guarantee strict enterprise multi-tenancy, algorithmic auditable tracking, and greenhouse gas (GHG) scoping, the system implements three core database models:

### A. `Tenant` Model
* **Fields:** `id` (UUID), `name` (VARCHAR), `tenant_code` (VARCHAR, Unique Index).
* **Purpose:** Serves as the primary operational container. All emission datasets carry a foreign key constraint linking back to this entity, ensuring total logical isolation of data across enterprise accounts.

### B. `EmissionRecord` Model
* **Fields:** `id` (UUID), `tenant` (FK), `scope_type` (ENUM: Scope 1, Scope 2, Scope 3), `source_type` (VARCHAR), `raw_data_payload` (JSON), `normalized_value_co2e` (DECIMAL), `status` (ENUM: Pending, Suspicious, Approved), `created_at` (DATETIME).
* **Purpose:** Tracks individual incoming activity ledger items. Stores the original raw payloads as JSON objects to preserve the source-of-truth mapping alongside the computed conversions.

### C. `AuditLog` Model
* **Fields:** `id` (UUID), `tenant` (FK), `record` (FK), `action_taken` (VARCHAR), `performed_by` (VARCHAR), `pre_state_snapshot` (JSON), `post_state_snapshot` (JSON), `timestamp` (DATETIME).
* **Purpose:** An immutable ledger. Any lifecycle modification or analyst review sign-off triggers a database transaction that appends a structural change delta snapshot, making the data compliance-ready for external auditors.

---

## 2. Unit Normalization Strategy
The ingestion engine implements stateless service workers (`DataIngestionService`) that isolate formula calculations from controller endpoints. Incoming activity volumes are structurally converted using standard international greenhouse gas metrics to output Metric Tons of CO2 equivalent ($MTCO_2e$):
* **Scope 1 (Direct Combustion):** $\text{Liters of Diesel} \times 0.00268 = \text{MTCO}_2\text{e}$
* **Scope 2 (Purchased Electricity):** $\text{kWh} \times 0.00085 = \text{MTCO}_2\text{e}$
* **Scope 3 (Value Chain Logistics):** $\text{Kilometers} \times 0.00012 = \text{MTCO}_2\text{e}$