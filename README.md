# Omnichannel Retail Data Model

An enterprise apparel retail ELT project that integrates messy Shopify frontend data, legacy POS backend data, and inventory flows into a single analytics-ready model.

[![CI](https://github.com/pujaghimire/omnichannel-retail-data-model/actions/workflows/ci.yml/badge.svg)](https://github.com/pujaghimire/omnichannel-retail-data-model/actions)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org)

**Tagline:** Enterprise apparel ELT — unify Shopify + POS sales, resolve customers, and track inventory (Python, dbt, BigQuery-ready).

Short repo description (for GitHub landing page)

An enterprise apparel ELT that simulates omnichannel sales and inventory flows to demonstrate customer identity resolution and inventory tracking. Key tech: Python, SQL, dbt, DuckDB (local), BigQuery (cloud-ready), Airflow (orchestration).

Curated bullets for the landing page:

- Problem: Disjointed frontend (Shopify) and legacy in-store (POS) data prevents accurate omnichannel analytics and customer identity resolution.
- Solution: Automated ELT using dbt to normalize JSON payloads, union channel data, resolve customers, and track inventory by SKU and store.
- Why it matters: Shows end-to-end analytics engineering — data generation, testing, transformation, and orchestration — ready to run locally or adapted for BigQuery.

## Project Summary

This repo showcases a full analytics engineering workflow for enterprise apparel retail. It shows how to:

-- integrate messy frontend Shopify JSON payloads with legacy backend POS records
-- simulate apparel inventory levels and track inventory against sales
-- convert source data into a clean, consistent dimensional model
-- combine online and in-store sales into a single omnichannel dataset
-- resolve customers across channels into a unified customer profile
-- run the pipeline locally using dbt and DuckDB

This project is a strong portfolio example for SQL, BigQuery, and dimensional modeling skills.

## What this project does

This project demonstrates a complete ELT pipeline for apparel retail, including data ingestion, transformation, and orchestration. It showcases:

-- SQL and dimensional modeling skills
-- dbt model development and pipeline orchestration
-- data integration from messy frontend and backend sources
-- inventory tracking and SKU availability modeling
-- local execution using DuckDB and dbt
-- dependency management with `pyproject.toml` and `uv`

1. Generates mock sales data for two channels:
   - Shopify frontend orders
   - legacy POS in-store transactions
2. Normalizes and standardizes both sources into a common order schema
3. Combines online and in-store orders into a single omnichannel dataset
4. Resolves customers across channels into a unified customer profile

## Key files and folders

- `src/data_generator.py` — creates sample CSV files for Shopify, legacy POS, and inventory data
- `shopify_orders.csv` — generated Shopify order data
- `legacy_pos_orders.csv` — generated legacy POS order data
- `dbt_project/seeds/inventory_levels.csv` — generated apparel inventory data
- `dbt_project/dbt_project.yml` — dbt project configuration
- `dbt_project/profiles.yml` — local DuckDB profile configuration for dbt
- `dbt_project/profiles.bigquery.yml` — sample BigQuery profile for cloud deployment
- `dbt_project/models/staging/` — staging models for each source
- `dbt_project/models/intermediate/` — combined, customer resolution, and inventory status models
- `airflow/dags/omnichannel_retail_pipeline.py` — Airflow DAG to orchestrate the ETL pipeline
- `pyproject.toml` — project dependencies
- `uv.lock` — locked dependency graph for reproducible installs

## Getting started

### 1. Install `uv`

If you have not installed `uv`, install it with pip:

```bash
python -m pip install uv
```

### 2. Install dependencies

From the project root:

```bash
cd /Users/Puja/omnichannel-retail-data-model
uv pip install .
```

### 3. Generate mock data

Run the data generator to refresh the source CSV files:

```bash
python src/data_generator.py
```

This creates:

- `shopify_orders.csv`
- `legacy_pos_orders.csv`
- `inventory_levels.csv`

### 4. Run the dbt pipeline locally

```bash
cd dbt_project
dbt seed --profiles-dir .
dbt run --profiles-dir .
```

### 5. Verify results

The dbt pipeline creates the following models in DuckDB:

- `stg_shopify_orders`
- `stg_legacy_pos_orders`
- `int_omnichannel_orders`
- `int_customer_resolution`
- `stg_inventory_levels`
- `int_inventory_status`

You can query the local DuckDB database at `dbt_project/duckdb.db`.

## Run tests

After installing dependencies, run the repo tests with one of these commands:

```bash
pytest
```

or, for the exact interpreter used by the repo:

```bash
python -m pytest
```

To verify Python coverage for the data generator code:

```bash
python -m pytest --cov=src
```

## If you want to use BigQuery instead

This repo is configured to run locally with DuckDB by default. If you want to switch to BigQuery:

1. Update `dbt_project/profiles.yml` with your BigQuery credentials and project settings.
2. Or use the provided sample profile in `dbt_project/profiles.bigquery.yml`.
2. Install the `dbt-bigquery` adapter:

```bash
uv pip install dbt-bigquery
```

3. Run dbt as usual:

```bash
dbt seed --profiles-dir .
dbt run --profiles-dir .
```

## Airflow orchestration

This repository includes an Airflow DAG at `airflow/dags/omnichannel_retail_pipeline.py` that can run the data generator and dbt pipeline in sequence.

To run with Airflow, install Airflow via the optional dependency group:

```bash
uv pip install .[airflow]
```

Then configure Airflow and place the repo under your `AIRFLOW_HOME` or use a local Airflow deployment.

## Why this is a strong showcase project

- Demonstrates a full end-to-end analytics workflow
- Shows integration of messy JSON-based frontend data with legacy backend records
- Uses dbt to enforce modular transformation logic
- Includes customer resolution logic for omnichannel analytics
- Follows modern Python dependency management with `pyproject.toml`

## Recommended GitHub presentation

Make sure the repository includes:

- a clear README with setup and execution steps
- a clean `.gitignore` to exclude environment and dbt artifacts
- a sample data generation workflow
- notes on how to switch between local DuckDB and cloud analytics platforms
