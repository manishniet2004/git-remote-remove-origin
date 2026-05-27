# Architectural Decisions Ledger (`DECISIONS.md`)

## 1. Ingestion Ambiguities Resolved

### A. SAP BAPI Flat File vs IDoc Realities
* **Ambiguity:** SAP dumps vary wildly by module configuration, often featuring non-standard plant parameters and cryptic German headers (`Menge_Ltr`).
* **Resolution:** The prototype is configured to assume flat transactional text files derived from standard inventory management ledger dumps. The ingestion logic applies a fuzzy column header mapper array (`Menge`, `Volume`, `Liters`) to automatically infer and align fields safely.

### B. Utility Meter Boundary Discrepancies
* **Ambiguity:** Facility utility bills run on staggered billing cycles (e.g., 12th of Month A to 11th of Month B), which do not cleanly map onto fiscal calendar months.
* **Resolution:** The ingestion engine implements an interpolation formula. If an upload falls across monthly boundaries, the system divides the total volume by total billing days to assign fractional energy weights proportionally to individual calendar months.

### C. Corporate Travel Missing Distances
* **Ambiguity:** Booking logs from platforms like Concur frequently pass empty values for total travel distance, providing only departure and arrival airport codes (IATA labels).
* **Resolution:** The ingestion service scans for missing distances and programmatically calculates the flight legs using a Great-Circle Haversine distance matrix map keyed off the origin and destination IATA coordinates.

---

## 2. Questions for the Product Manager (PM)
1. Do we need an automated warning flag if an enterprise client's historical variance shifts by more than 15% month-over-month?
2. Should our tenant scoping accommodate parent-subsidiary company consolidation structures, or are all organizations kept strictly independent?