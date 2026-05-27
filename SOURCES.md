# Supply Chain Source Research (`SOURCES.md`)

## 1. SAP Fuel Procurement (Module: MM / IM)
* [cite_start]**Real-World Reality:** Enterprise supply chains typically export transaction lines via standard BAPIs (like `BAPI_GOODSMVT_GETITEMS`) as flat structured data files[cite: 25]. [cite_start]These exports frequently use obscure language column keys (e.g., `Menge_Ltr` for quantity) and non-descript integer plant codes[cite: 26].
* **Potential Failure Vector:** If an on-site logging engineer updates warehouse fuel logs using non-standard localized unit strings instead of master registry configuration variables, the automated extraction layout will fail.

## 2. Utilities Electricity Data
* [cite_start]**Real-World Reality:** Facilities management groups universally rely on monthly utility web portal exports or basic PDF invoice dumps[cite: 29]. [cite_start]These bills introduce overlapping billing cycles that do not cleanly align with standard calendar boundaries[cite: 30].
* **Potential Failure Vector:** A structural layout change or font alteration by a regional electricity provider's utility statement layout breaks string extraction patterns or CSV header lookup tables.

## 3. Corporate Travel Logistics (Concur/Navan API)
* [cite_start]**Real-World Reality:** Enterprise corporate travel APIs deliver multi-nested payloads mapping transport categories directly to distinct carbon emission bands (e.g., short-haul flights vs. hotel nights)[cite: 31, 32]. 
* [cite_start]**Potential Failure Vector:** Flight segment objects frequently pass empty distance metrics when a flight routing is altered mid-trip, forcing the application framework to fallback onto geographic Haversine matrices using only origin/destination IATA code strings[cite: 33].