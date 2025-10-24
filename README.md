# Movie Data Engineering — ETL Project

## Overview
This repository contains a small ETL pipeline that ingests MovieLens CSVs, enriches and transforms movie metadata, stores results in SQLite, and answers analytic questions using SQL.

## Files
- `etl.py`       — ETL script (run from repo root)
- `schema.sql`   — SQL schema used to create tables
- `queries.sql`  — Analytical SQL queries answering assignment questions
- `README.md`    — This file

## Setup & Run (Windows PowerShell)
1. Create & activate venv:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
