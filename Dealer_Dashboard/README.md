# Dealer Dashboard

A standalone Power BI dashboard for US new and used car dealers.

## Purpose

Give dealer leadership a clean one-page view of sales, inventory, gross profit, and lead performance across a two-year sample period.

## Scope

- Audience: dealer principals, general managers, sales managers, and inventory managers
- Data source: synthetic dealer performance dataset for Power BI modeling and design work
- Key stakeholders: sales leadership, finance, operations, and inventory teams

## Design direction

This build is intentionally different from the sales dashboard in this workspace.

- Use a distinct layout and chart mix
- Keep the page simple but modern
- Support both dark and light mode themes
- Emphasize dealership operations, not generic sales reporting

## One-page layout

Recommended visual structure:

- KPI strip: total retail units, gross profit, average selling price, inventory turn, lead-to-sale conversion
- Trend visual: monthly revenue and gross profit over time
- Mix visual: new vs used unit share by month
- Inventory visual: aging buckets or days-in-stock distribution
- Comparison visual: top makes or models by gross profit
- Detail visual: dealer performance matrix with conditional formatting

## Common DAX measures

- Total Retail Units
- New Units Sold
- Used Units Sold
- Total Revenue
- Total Gross Profit
- Gross Margin %
- Average Selling Price
- Average Front-End Gross
- Average Back-End Gross
- Inventory Turns
- Average Days in Stock
- Lead-to-Sale Conversion %
- Month-over-Month Revenue Growth %
- Year-over-Year Revenue Growth %
- Rolling 12M Revenue
- Rolling 12M Gross Profit

See [dax-measures.md](dax-measures.md) for starter DAX patterns and [visual-spec.md](visual-spec.md) for the report layout.

## Sample data

The `data/` folder contains a 2-year sample dataset with no PHI or direct PII. The sample includes dealer, vehicle, sales, inventory, and lead fields that are realistic for a US dealership environment.

## Files included

- `README.md`
- `ai-notes.md`
- `assets/`
- `data/`
- `pbip/`
- `theme/`

## How to use

1. Open the folder in Power BI as a PBIP project workspace.
2. Load the sample CSV files from `data/`.
3. Apply the matching theme JSON file from `theme/`.
4. Build the one-page report with the layout and measure list above.

## Notes

This starter repo is designed to be extracted into its own GitHub repository once the report is assembled.