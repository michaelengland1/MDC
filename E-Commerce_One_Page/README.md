# E-Commerce One Page Dashboard

This folder contains a starter Power BI / PBIP-style implementation for a US-based e-commerce business.

## Contents
- config/products.template.json - base product catalog and brand colors (the "everything is the same" template)
- config/prospects/ - per-prospect copies of the config (see config/prospects/README.md)
- data/transactions_500.csv - synthetic Shopify-style transaction dataset with 500 rows
- docs/dax-measures.md - DAX measures for the overview page and drill-through pages
- docs/visual-spec.md - page layout and visual recommendations
- pbip/E-Commerce_One_Page.pbip - placeholder PBIP project file for the report structure
- scripts/generate_transactions.py - reproducible generator for the sample data
- scripts/generate_theme.py - generates light/dark Power BI theme JSON from the config colors

## Dataset assumptions
- Currency: USD
- Locale: United States
- Business model: direct-to-consumer e-commerce
- Source-style: Shopify transaction export concepts

## Suggested report pages
1. Overview page
2. Customer drill-through
3. Product drill-through
4. Order drill-through

## Reusing this dashboard for a prospect

This folder stays a neutral template. To make a prospect-specific copy, only the config changes — no repo duplication, no code edits:

1. Copy `config/products.template.json` to `config/prospects/<prospect-slug>.json` and edit `brand_name`, `products`, and `colors`.
2. Regenerate the data:
   ```
   python scripts/generate_transactions.py --config config/prospects/<prospect-slug>.json --output data/transactions_<prospect-slug>.csv
   ```
3. Regenerate the theme files:
   ```
   python scripts/generate_theme.py --config config/prospects/<prospect-slug>.json --name <prospect-slug>
   ```
4. In Power BI, point the report to the new CSV and apply the new theme file(s) from `theme/`.

See [config/prospects/README.md](config/prospects/README.md) for the config file convention.

