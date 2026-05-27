# Multi-Tenant ESG Carbon Accounting & Analytics Platform

A professional full-stack Environmental, Social, and Governance (ESG) web application designed to track, calculate, and visualize multi-tenant greenhouse gas (GHG) corporate emissions. Built with a robust **Django REST Framework** backend core and a high-performance, responsive **React (Vite) + Tailwind CSS v4** analytical dashboard frontend.

---

## 🚀 Key Framework Features

### 1. Robust Multi-Tenant Architecture
* Complete isolation of data per corporate tenant using unique organization codes (`tenant_code`).
* Scalable schema design built to safely manage multiple distinct enterprise tenants simultaneously.

### 2. Automated Regulatory Calculation Engine
* Built-in ingestion service layer following global **GHG Protocol** methodologies.
* Converts raw corporate activity logs dynamically into Metric Tons of CO2 equivalent ($MTCO_2e$) using emission factor standards:
  * **Scope 1 (Direct):** Fuel/Diesel combustion calculations.
  * **Scope 2 (Indirect):** Grid electricity consumption ($kWh$).
  * **Scope 3 (Value Chain):** Business travel distances ($km$).

### 3. Immutable Security Audit Trails
* Automatic background tracking of data insertions, recalculations, and administrative modifications using an automated `AuditLog` structure to maintain corporate compliance reporting transparency.

### 4. High-Performance Executive Dashboard
* Real-time analytical data streaming using asynchronous REST API handshakes.
* Powered by **Tailwind CSS v4** and **Recharts** to present crisp metric cards, responsive emission trend bar charts, and proportional donut charts.

---

## 🛠️ System Tech Stack

* **Backend Engine:** Python 3.x, Django 5.x, Django REST Framework (DRF)
* **Frontend Ecosystem:** React 18+, Vite 8+, Tailwind CSS v4, Recharts, Lucide React
* **Database Engine:** SQLite3 (Development relational instance)

---

## 📊 GHG Protocol Scope Framework In Use

The calculation engine uses the following specialized standard logic models:

| Emission Scope | Activity Tracked | Unit Checked | Calculation Mapping Rule |
| :--- | :--- | :--- | :--- |
| **Scope 1** | Diesel Combustion | Liters | $\text{Liters} \times 0.00268 = \text{MTCO}_2\text{e}$ |
| **Scope 2** | Electricity Usage | kWh | $\text{kWh} \times 0.00085 = \text{MTCO}_2\text{e}$ |
| **Scope 3** | Employee Travel | Kilometers | $\text{km} \times 0.00012 = \text{MTCO}_2\text{e}$ |

---

## 📂 Project Architecture Directory Structure

```text
breathe-esg-assignment/
│
├── core_backend/                # Django Main Project System Root
│   ├── settings.py              # Application settings & CORS middleware rules
│   ├── urls.py                  # Project routing entrypoints
│   └── ...
│
├── emissions/                   # Core Django Application Engine
│   ├── models.py                # Database Blueprints (Tenant, EmissionRecord, AuditLog)
│   ├── services.py              # Logic Engine (DataIngestionService formula computations)
│   ├── views.py                 # REST Aggregation API endpoints
│   ├── urls.py                  # API specific routings
│   └── admin.py                 # Customized Admin Board configurations
│
├── frontend/                    # Vite React Client Workspace Root
│   ├── src/
│   │   ├── App.jsx              # Main Dashboard Code (Fetch API + Charts)
│   │   ├── index.css            # Tailwind v4 Directives Configuration
│   │   └── main.jsx             # React DOM injection base
│   ├── vite.config.js           # Vite server optimization with @tailwindcss/vite
│   └── package.json             # Node client dependencies registry
│
├── db.sqlite3                   # Active relational architecture database
├── manage.py                    # Django native terminal interface agent
└── requirements.txt             # Frozen Python workspace package signatures