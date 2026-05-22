Omnichannel Retail Data Model — Enterprise apparel retail ELT

Short one-line description

An enterprise apparel retail ELT project that simulates omnichannel sales and inventory flows to demonstrate customer identity resolution and inventory tracking.

Curated landing-page bullets

- Problem: Disjointed frontend (Shopify) and legacy in-store (POS) data prevents accurate omnichannel analytics and customer identity resolution.
- Solution: Automated ELT with modular dbt models that normalize messy JSON payloads, union channel data, and compute a unified customer profile and inventory status.
- Key tech: Python, SQL, dbt, DuckDB (local), BigQuery (cloud-ready), Apache Airflow (orchestration).
- Quick run: see `README.md` — generate data, run `dbt seed`, then `dbt run` (local DuckDB profile included).
