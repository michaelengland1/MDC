# Financial Data Model Architecture

## Overview

This document describes the star schema architecture used in the Financial Dashboard and how to apply it to new financial reporting projects.

## Why Star Schema?

✅ **Performance**: Optimized for analytical queries and aggregations
✅ **Simplicity**: Easy to understand and navigate for users
✅ **Scalability**: Handles large datasets efficiently
✅ **Flexibility**: Easy to add new dimensions or measures
✅ **Maintainability**: Clear separation of concerns

## Star Schema Pattern

```
                    ┌─────────────────┐
                    │  Fact_Finance   │
                    │  (Transactions) │
                    └─────────────────┘
                           │
            ┌──────────────┼──────────────┐
            │              │              │
       ┌────▼────┐    ┌────▼────┐    ┌──▼──────┐
       │Dim_Date │    │Dim_GL   │    │Dim_Dept │
       └─────────┘    │Account  │    └─────────┘
                      └─────────┘
```

## Core Tables

### 1. Fact Table: `FactFinance` (or `Fact_GL`, `Fact_Balance`)

The central fact table containing the actual financial data.

**Purpose**: Store all financial transactions or balances

**Key Columns**:
```
DateKey (FK to Dim_Date)
AccountKey (FK to Dim_GL)
DepartmentKey (FK to Dim_Department)
Amount
TransactionType (Debit/Credit)
Period
FiscalYear
```

**Characteristics**:
- One row per transaction OR one row per account per period
- Stored at finest grain (level of detail)
- Additive measures (sum up meaningfully)
- Typically large volume of data
- Indexed on foreign keys

**Example Structure**:
```
| DateKey | AccountKey | DepartmentKey | Amount  | FiscalYear | Period |
|---------|------------|---------------|---------|------------|--------|
| 20261231| 1001       | 100           | 50000   | 2026       | Oct    |
| 20261231| 1002       | 100           | 25000   | 2026       | Oct    |
| 20261231| 2001       | 100           | (15000) | 2026       | Oct    |
```

### 2. Dimension Table: `DimDate`

Time-based dimension for filtering and time calculations.

**Key Columns**:
```
DateKey (PK)
FullDate
Year
Quarter
Month
MonthName
MonthNumber
FiscalYear
FiscalQuarter
FiscalMonth
FiscalMonthNo
Day
DayOfWeek
WeekOfYear
IsCurrentMonth
IsCurrentYear
```

**Benefits**:
- Fast date-based filtering
- Consistent fiscal period definitions
- Easy time intelligence calculations
- Flags for current period highlighting

### 3. Dimension Table: `DimAccount` (GL Master)

Account hierarchy and classification.

**Key Columns**:
```
AccountKey (PK)
GLAccountNumber (Business Key)
AccountName
AccountDescription
AccountType (Asset, Liability, Equity, Revenue, Expense)
ParentAccountKey (Self-join for hierarchy)
IsActive
IsHeader (subtotal row)
SortOrder
Category
SubCategory
```

**Hierarchy Structure**:
```
Assets (Header)
  ├── Current Assets (Header)
  │   ├── Cash
  │   ├── Accounts Receivable
  │   └── Inventory
  └── Fixed Assets (Header)
      ├── Property & Equipment
      └── Accumulated Depreciation
```

### 4. Dimension Table: `DimDepartment`

Organizational structure.

**Key Columns**:
```
DepartmentKey (PK)
DepartmentCode
DepartmentName
Manager
CostCenter
IsActive
ParentDepartmentKey (for hierarchy)
```

## Relationships

### Primary Relationships

```
FactFinance.DateKey → DimDate.DateKey (Many-to-One)
FactFinance.AccountKey → DimAccount.AccountKey (Many-to-One)
FactFinance.DepartmentKey → DimDepartment.DepartmentKey (Many-to-One)
```

### Properties

✅ **Direction**: One-to-Many (Dimension → Fact)
✅ **Cardinality**: Single, Inactive after grouping
✅ **Filter Direction**: Single (dimension filters fact)
✅ **Referential Integrity**: Assumed

## Best Practices

### 1. Naming Conventions
- **Fact Tables**: `Fact_[Measure]` (e.g., `Fact_Finance`)
- **Dimension Tables**: `Dim_[Entity]` (e.g., `Dim_Date`)
- **Keys**: `[Table]Key` for surrogate keys

### 2. Data Quality
- Referential integrity on all foreign keys
- Consistent date coverage
- Account validation
- NULL handling with -1 or "Unknown"

### 3. Performance Optimization
- Index all foreign key columns
- Partition large tables by date/fiscal year
- Create aggregation tables for common queries
- Use column store compression

## Common Variations

### Variation 1: Monthly Snapshots
- Grain: One row per account per month
- Good for balance sheet analysis

### Variation 2: Multi-Currency
- Add DimCurrency dimension
- Store amounts in local and reporting currency

### Variation 3: Budgets
- Separate FactBudget table OR
- Add IsBudget column to fact table

---

**Next**: Review `measure-organization-guide.md` for building calculations on this model.
