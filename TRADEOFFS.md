# Strategic Engineering Tradeoffs (`TRADEOFFS.md`)

[cite_start]To deliver a robust prototype within the strict 4-day sprint[cite: 9], the following three engineering decisions were intentionally made to prioritize architectural reliability over feature scope:

## 1. Asynchronous Background Workers (`Celery` + `Redis`)
* [cite_start]**The Tradeoff:** Large enterprise SAP file parses should ideally run concurrently outside the main web request thread[cite: 25]. However, spinning up a Celery worker queue adds significant system overhead and deployment dependencies.
* **The Solution:** For this initial prototype, incoming data batches are processed synchronously inline within an active request-response lifecycle loop. This keeps execution entirely zero-dependency and easy to evaluate while maintaining flawless formula validation.

## 2. Global IAM Single Sign-On (SSO) OAuth Integrations
* **The Tradeoff:** True enterprise integration requires multi-tenant identity federation protocols (such as SAML 2.0 or OpenID Connect). Building full authentication shifts core development focus away from solving the primary data ingestion mapping challenges.
* [cite_start]**The Solution:** We chose to manage user context isolation directly through unique tenant authorization parameter keys in the request stream, ensuring clean multi-tenant separation without identity provider overhead[cite: 39].

## 3. Dynamic Emission Factor Management UI
* **The Tradeoff:** Greenhouse gas conversion indexes change slightly depending on changing regional power grids and global regulatory laws. 
* **The Solution:** Hardcoding conversion constants directly within an isolated, encapsulated service utility wrapper module ensures zero risk of database configuration corruption during initial prototype reviews. It can be effortlessly refactored into a separate database table model via an standard migration later.