# Agents.MD

This repository does not include a custom AI agent workflow or an automated agent process.

The project is focused on data engineering, dbt modeling, and local analytics execution with DuckDB.

## Why this file exists

- It documents that the repository is not driven by an AI agent.
- It is included as a placeholder for any future agent-related documentation.
- The project execution is manual and reproducible using standard Python and dbt commands.

## Project summary

- Generates synthetic Shopify and legacy POS data
- Normalizes both sources into staging models
- Unions the data into a single omnichannel orders model
- Resolves customer identities across channels
- Runs locally with dbt and DuckDB, with optional BigQuery support

## Usage

Use the commands in `README.md` to install dependencies, generate data, run dbt, and execute tests.
