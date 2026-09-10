# Data

Synthetic dealership sample data for Dealer Dashboard.

## Tables

- `dealers.csv` - dealer dimension with store and region attributes
- `vehicle_catalog.csv` - sample vehicle reference data
- `dealer_monthly_metrics.csv` - monthly operating summary by dealer
- `sales_transactions.csv` - transaction-level sample sales records
- `inventory_snapshot.csv` - monthly inventory and aging summary by dealer
- `leads.csv` - sample lead and conversion records without PHI/PII

## Added field groups

- Finance and lender: `IsFinanced`, `DealType`, `LenderName`, `APR`, `TermMonths`, `AmountFinanced`, `DownPayment`, `FinanceReserve`, `ApprovalHours`
- Upgrades and products: `UpgradePackage`, `UpgradeRevenue`, `WarrantySold`, `GAPSold`, `ServiceContractSold`
- Sales accountability: `SalespersonID`, `SalespersonName`, `SalesTeam`, `FandIManager`, lead assignment fields
- Appointment funnel: `ResponseMinutes`, `AppointmentSet`, `AppointmentShow`, `FunnelStage`, `CreditTierBand`

## Rules

- No full names, phone numbers, email addresses, or other direct PII
- Use US cities, states, makes, and models only
- Keep all dates and values realistic for a two-year Power BI demo model