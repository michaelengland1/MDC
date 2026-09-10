# Data Dictionary

## dealers.csv

| Column | Description |
| --- | --- |
| DealerID | Unique dealer key |
| DealerName | Dealer store name |
| City | US city |
| State | US state abbreviation |
| Region | Sales region |
| FranchiseType | Brand family or mixed franchise |
| OpenYear | Year opened |

## vehicle_catalog.csv

| Column | Description |
| --- | --- |
| VehicleID | Unique vehicle key |
| Make | Vehicle make |
| Model | Vehicle model |
| Trim | Trim level |
| BodyStyle | Body style |
| Powertrain | Engine or drivetrain type |
| Condition | New or used |
| MSRP | Suggested retail price |
| Segment | Compact, mid-size, SUV, truck, luxury, or EV |

## dealer_monthly_metrics.csv

| Column | Description |
| --- | --- |
| MonthStart | First day of month |
| DealerID | Dealer key |
| NewUnitsSold | New retail units sold |
| UsedUnitsSold | Used retail units sold |
| Revenue | Total sales revenue |
| COGS | Total cost of goods sold |
| GrossProfit | Revenue less COGS |
| LeadCount | Total leads received |
| ClosedLeads | Leads converted to sales |
| AvgSellingPrice | Average selling price |
| AvgDaysInStock | Average days in inventory |
| InventoryUnits | Total inventory units on hand |
| FinancePenetrationPct | Share of deals with finance participation |
| FinancedDeals | Number of financed deals in the month |
| CashDeals | Number of cash deals in the month |
| LeaseDeals | Number of lease deals in the month |
| FinanceReserve | Estimated finance reserve income |
| UpgradeRevenue | Revenue from upgrade packages |
| ProductRevenue | Revenue from F&I products and add-ons |
| WarrantyAttachPct | Warranty attachment rate |
| GAPAttachPct | GAP attachment rate |
| AvgAPR | Average APR for financed deals |
| AvgApprovalHours | Average lender approval turnaround |

## sales_transactions.csv

| Column | Description |
| --- | --- |
| SaleDate | Transaction date |
| DealerID | Dealer key |
| StockNumber | Stock reference |
| VIN | Synthetic VIN |
| Condition | New or used |
| Make | Vehicle make |
| Model | Vehicle model |
| Trim | Trim level |
| BodyStyle | Body style |
| SalePrice | Final transaction price |
| FrontEndGross | Front-end gross profit |
| BackEndGross | Back-end gross profit |
| GrossProfit | Total gross profit |
| DaysInStock | Days on lot before sale |
| LeadSource | Origin of lead |
| FinanceSource | Finance source category |
| SalespersonID | Synthetic salesperson identifier |
| SalespersonName | Synthetic salesperson name |
| SalesTeam | Sales team assignment |
| FandIManager | Synthetic F&I manager name |
| DealType | Cash, finance, or lease |
| IsFinanced | Indicates whether deal was financed |
| LenderName | Lender used for financed deals |
| APR | Interest rate for financed deals |
| TermMonths | Loan or lease term |
| DownPayment | Customer down payment amount |
| AmountFinanced | Amount financed after down payment |
| TradeInFlag | Indicates whether trade-in was included |
| TradeInAllowance | Trade-in credit value |
| UpgradePackage | Sold upgrade package type |
| UpgradeRevenue | Revenue from upgrade package |
| WarrantySold | Indicates warranty product sold |
| GAPSold | Indicates GAP product sold |
| ServiceContractSold | Indicates service contract sold |
| FinanceReserve | Estimated reserve earned on financing |
| ApprovalHours | Time to lender approval |
| DocFee | Standard documentation fee |

## inventory_snapshot.csv

| Column | Description |
| --- | --- |
| SnapshotMonth | Month of inventory snapshot |
| DealerID | Dealer key |
| NewInventoryUnits | New units on hand |
| UsedInventoryUnits | Used units on hand |
| Aged30Plus | Units aged 30+ days |
| Aged60Plus | Units aged 60+ days |
| Aged90Plus | Units aged 90+ days |
| AvgLotAgeDays | Average lot age |

## leads.csv

| Column | Description |
| --- | --- |
| LeadDate | Lead creation date |
| DealerID | Dealer key |
| LeadSource | Lead source channel |
| LeadStatus | Current lead status |
| VehicleInterest | Broad vehicle interest |
| Make | Interested make |
| Model | Interested model |
| Condition | New or used |
| DaysToClose | Days from lead to close |
| Result | Won or lost |
| ContactMethod | Contact channel, no personal contact data included |
| AssignedSalespersonID | Synthetic assigned salesperson identifier |
| AssignedSalespersonName | Synthetic assigned salesperson name |
| ResponseMinutes | Minutes to first lead response |
| AppointmentSet | Indicates appointment was set |
| AppointmentShow | Indicates customer showed for appointment |
| CreditTierBand | Synthetic credit tier category |
| EstimatedBudget | Approximate monthly lead budget profile |
| FunnelStage | Simplified funnel stage |