# DAX Measures

Use these as the starting measure set for the Dealer Dashboard report.

## Core KPIs

```DAX
Total Retail Units =
SUM ( dealer_monthly_metrics[NewUnitsSold] )
    + SUM ( dealer_monthly_metrics[UsedUnitsSold] )

Total Revenue =
SUM ( dealer_monthly_metrics[Revenue] )

Total Gross Profit =
SUM ( dealer_monthly_metrics[GrossProfit] )

Gross Margin % =
DIVIDE ( [Total Gross Profit], [Total Revenue] )

Average Selling Price =
DIVIDE ( [Total Revenue], [Total Retail Units] )

Gross Per Unit =
DIVIDE ( [Total Gross Profit], [Total Retail Units] )
```

## Inventory and efficiency

```DAX
Average Days In Stock =
AVERAGE ( dealer_monthly_metrics[AvgDaysInStock] )

Inventory Units =
SUM ( dealer_monthly_metrics[InventoryUnits] )

Inventory Turns =
DIVIDE ( [Total Retail Units], [Inventory Units] )

Units Aged 60+ =
SUM ( inventory_snapshot[Aged60Plus] )

Units Aged 90+ =
SUM ( inventory_snapshot[Aged90Plus] )
```

## Lead conversion

```DAX
Leads Received =
SUM ( dealer_monthly_metrics[LeadCount] )

Leads Closed =
SUM ( dealer_monthly_metrics[ClosedLeads] )

Lead-to-Sale Conversion % =
DIVIDE ( [Leads Closed], [Leads Received] )

Average Response Minutes =
AVERAGE ( leads[ResponseMinutes] )

Appointment Set Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( leads ), leads[AppointmentSet] = "Yes" ),
    COUNTROWS ( leads )
)

Appointment Show Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( leads ), leads[AppointmentShow] = "Yes" ),
    CALCULATE ( COUNTROWS ( leads ), leads[AppointmentSet] = "Yes" )
)
```

## Time intelligence

```DAX
Revenue MTD =
CALCULATE ( [Total Revenue], DATESMTD ( 'Date'[Date] ) )

Revenue Rolling 12M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( 'Date'[Date], MAX ( 'Date'[Date] ), -12, MONTH )
)

Revenue YoY % =
VAR CurrentRevenue = [Total Revenue]
VAR PriorRevenue = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )
RETURN
    DIVIDE ( CurrentRevenue - PriorRevenue, PriorRevenue )

Gross Profit YoY % =
VAR CurrentGross = [Total Gross Profit]
VAR PriorGross = CALCULATE ( [Total Gross Profit], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )
RETURN
    DIVIDE ( CurrentGross - PriorGross, PriorGross )
```

## Finance and lender

```DAX
Financed Deals =
SUM ( dealer_monthly_metrics[FinancedDeals] )

Cash Deals =
SUM ( dealer_monthly_metrics[CashDeals] )

Lease Deals =
SUM ( dealer_monthly_metrics[LeaseDeals] )

Finance Penetration % =
DIVIDE ( [Financed Deals], [Total Retail Units] )

Finance Reserve =
SUM ( sales_transactions[FinanceReserve] )

Average APR =
AVERAGE ( sales_transactions[APR] )

Average Approval Hours =
AVERAGE ( sales_transactions[ApprovalHours] )
```

## Upgrades and product attachment

```DAX
Upgrade Revenue =
SUM ( sales_transactions[UpgradeRevenue] )

Product Revenue =
SUM ( dealer_monthly_metrics[ProductRevenue] )

Upgrade Attach Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[UpgradePackage] <> "None" ),
    COUNTROWS ( sales_transactions )
)

Warranty Attach Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[WarrantySold] = "Yes" ),
    COUNTROWS ( sales_transactions )
)

GAP Attach Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[GAPSold] = "Yes" ),
    COUNTROWS ( sales_transactions )
)
```

## Salesperson and F&I performance

```DAX
Units Sold (Transaction Count) =
COUNTROWS ( sales_transactions )

Average Gross Per Deal =
AVERAGE ( sales_transactions[GrossProfit] )

Average Front-End Gross =
AVERAGE ( sales_transactions[FrontEndGross] )

Average Back-End Gross =
AVERAGE ( sales_transactions[BackEndGross] )

Salesperson Finance Penetration % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[IsFinanced] = "Yes" ),
    COUNTROWS ( sales_transactions )
)
```

## Transaction detail

```DAX
Average Front-End Gross =
AVERAGE ( sales_transactions[FrontEndGross] )

Average Back-End Gross =
AVERAGE ( sales_transactions[BackEndGross] )

Certified Pre-Owned Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[CertifiedPreOwned] = "Yes" ),
    COUNTROWS ( sales_transactions )
)

Average Down Payment =
AVERAGE ( sales_transactions[DownPayment] )

Average Amount Financed =
AVERAGE ( sales_transactions[AmountFinanced] )

Trade-In Rate % =
DIVIDE (
    CALCULATE ( COUNTROWS ( sales_transactions ), sales_transactions[TradeInFlag] = "Yes" ),
    COUNTROWS ( sales_transactions )
)
```

## Notes

- Build a proper Date table before wiring the time intelligence measures.
- Use the monthly summary table for KPI cards and the transactions table for detailed vehicle views.
- Use salesperson and lender fields for ranking visuals and accountability slices.
- Keep all measures reusable across dark and light modes; only formatting should change with theme.