# Reconciliation & Validation Framework

## Overview

The Financial Dashboard includes a comprehensive data quality and reconciliation framework. This document explains how to build and implement similar validation checks in your financial dashboards.

## Purpose

Data reconciliation checks ensure:
✅ **Data Accuracy** - Transactions match source systems
✅ **Completeness** - All periods and accounts are present
✅ **Integrity** - Relationships and hierarchies are correct
✅ **Consistency** - Calculations and balances align

## Validation Check Categories

### 1. Reconciliation Checks (5+ checks)
Verify financial data balances and ties to source systems.

**Examples**:
- Balance sheet balances (Assets = Liabilities + Equity)
- P&L net income ties to balance sheet retained earnings
- Trial balance totals match GL
- Subsidiary accounts sum to parent accounts
- Prior period balances roll forward correctly

### 2. Completeness Checks (3+ checks)
Ensure no missing data or periods.

**Examples**:
- All required GL accounts present
- No gaps in monthly periods
- All cost centers populated
- Required dimensions have no nulls

### 3. Classification Checks (3+ checks)
Validate data structure and mappings.

**Examples**:
- All GL accounts classified correctly
- Account hierarchies complete
- No unmapped accounts in key categories
- Chart of accounts matches expectations

### 4. Consistency Checks (5+ checks)
Verify data relationships and logic.

**Examples**:
- Duplicate period detection
- Budget file integrity (totals match input)
- Accrual basis adjustments documented
- Statement dates align

### 5. Variance Checks (Optional)
Flag unusual or unexpected changes.

**Examples**:
- Variance % exceeds tolerance
- Unexpected account balance changes
- Expense ratio anomalies
- Cash flow inconsistencies

## Implementing Data Health Check Page

### Step 1: Create Validation Measures

```dax
// Reconciliation Check - Balance Sheet Balances
DH-01 Status = 
    VAR Assets = [Total Assets]
    VAR Liabilities = [Total Liabilities]
    VAR Equity = [Total Equity]
    VAR Difference = ABS(Assets - (Liabilities + Equity))
    RETURN
        IF(Difference < 0.01, "Pass", "FAIL")

// Classification Check - Unmapped Accounts
DH-05 Status =
    VAR UnmappedCount = COUNTA(FILTER(DimAccount, DimAccount[IsUnmapped] = TRUE))
    RETURN
        IF(UnmappedCount = 0, "Pass", "Review - " & UnmappedCount & " unmapped")

// Completeness Check - Missing Months
DH-08 Status =
    VAR ExpectedMonths = [Current Month Number]
    VAR ActualMonths = DISTINCTCOUNT(FactFinance[MonthNumber])
    RETURN
        IF(ActualMonths = ExpectedMonths, "Pass", "Warning - Missing periods")
```

### Step 2: Create Status Table

Build a table showing all checks with results:

| CheckID | CheckName | CheckType | Status | Details |
|---------|-----------|-----------|--------|---------|
| DH-01 | Balance Sheet | Reconciliation | Pass | - |
| DH-02 | P&L Tie | Reconciliation | Pass | - |
| DH-03 | Retained Earnings | Reconciliation | Pass | - |
| DH-04 | Cash Summary | Reconciliation | FAIL | Variance: $1,230 |
| DH-05 | Unmapped Accounts | Classification | Warning | 3 accounts |

### Step 3: Create Health Dashboard

Display as:

**Main Indicators**:
- Overall status (Pass/Warning/Fail)
- Count of checks by status
- Drill-down to individual check details

**Check Details Table**:
- Check ID and name
- Tier (Reconciliation, Classification, etc.)
- Status with color coding
- Notes/details for investigation

### Step 4: Investigation Tools

Add supporting visualizations:
- Unmapped accounts list
- Account balance comparison (actual vs expected)
- Duplicate period detection
- Variance analysis for unexpected changes

## Common Validation Patterns

### Pattern 1: Balance Reconciliation
```dax
Check Balance = 
    VAR LeftSide = SUM(FactFinance[DebitAmount])
    VAR RightSide = SUM(FactFinance[CreditAmount])
    RETURN
        IF(ABS(LeftSide - RightSide) < 0.01, "Pass", "FAIL: " & (LeftSide - RightSide))
```

### Pattern 2: Hierarchy Validation
```dax
Check Hierarchy = 
    VAR ParentSum = [Parent Account Balance]
    VAR ChildSum = [Sum of Child Accounts]
    VAR Difference = ABS(ParentSum - ChildSum)
    RETURN
        IF(Difference < 0.01, "Pass", "Review: " & Difference)
```

### Pattern 3: Duplicate Detection
```dax
Check Duplicates = 
    VAR DupCount = SUMPRODUCT(
        (COUNTIFS(FactFinance[Account], FactFinance[Account], 
                  FactFinance[Period], FactFinance[Period]) > 1) * 1
    )
    RETURN
        IF(DupCount = 0, "Pass", "FAIL: " & DupCount & " duplicates")
```

### Pattern 4: Required Field Check
```dax
Check Required Fields = 
    VAR NullCount = CALCULATE(COUNTA(FactFinance[Account]), 
                              FILTER(FactFinance, ISBLANK(FactFinance[Account])))
    RETURN
        IF(NullCount = 0, "Pass", "FAIL: " & NullCount & " null values")
```

### Pattern 5: Completeness Check
```dax
Check Period Coverage = 
    VAR MinDate = MIN(FactFinance[Date])
    VAR MaxDate = MAX(FactFinance[Date])
    VAR ExpectedMonths = DATEDIFF(MinDate, MaxDate, MONTH) + 1
    VAR ActualMonths = DISTINCTCOUNT(FactFinance[Month])
    RETURN
        IF(ActualMonths = ExpectedMonths, "Pass", 
           "Warning: " & (ExpectedMonths - ActualMonths) & " months missing")
```

## Health Check Methodology

### Monthly Close Process

**Before close is locked**:
1. Run all reconciliation checks (must all pass)
2. Review any warnings from classification/completeness checks
3. Investigate and document any FAIL results
4. Approve data quality before proceeding to reporting

**During reporting**:
1. Display data health checks prominently
2. Flag any checks that show warnings or failures
3. Add notes to explain known issues
4. Track remediation actions

**Documentation**:
- Keep log of check results by period
- Document any approved exceptions
- Track remediation time and costs
- Use history for forecasting close timeline

## Integration with Financial Close

### Checkpoint 1: Data Import (Day 1)
✓ All data imported from source systems
✓ Completeness checks pass
✓ No missing accounts or periods

### Checkpoint 2: Initial Review (Day 2)
✓ Reconciliation checks pass
✓ Trial balance totals verified
✓ No duplicate transactions

### Checkpoint 3: Adjustments (Day 3-4)
✓ Accrual adjustments documented
✓ Classification adjustments complete
✓ Budget allocations finalized

### Checkpoint 4: Final Review (Day 5)
✓ All validation checks pass
✓ P&L ties to balance sheet
✓ Cash flows reconcile
✓ Ready for approval

## Maintenance & Enhancements

### As Business Changes
- Add new GL accounts to dimension
- Update account hierarchies
- Add new check categories
- Revise tolerance thresholds

### Seasonal Adjustments
- Adjust expected ranges by season
- Review variance thresholds
- Document seasonal patterns

### Continuous Improvement
- Track which checks catch issues most often
- Eliminate checks that never fail (or always fail)
- Add new checks for areas of concern
- Refine check logic based on close experience

## Best Practices

✅ **Keep It Simple**: Fewer well-designed checks beat many confusing ones
✅ **Document Everything**: Why each check exists and how to interpret results
✅ **Make It Visual**: Use colors (Green=Pass, Yellow=Warning, Red=Fail)
✅ **Enable Drill-Down**: Allow users to investigate failing checks
✅ **Schedule Regularly**: Run checks at defined points in close process
✅ **Track History**: Keep record of results over time
✅ **Automate**: Most checks should calculate automatically

## Related Files

- `../data-model/star-schema-pattern.md` - Data model for validation
- `../measures/financial-measures-library.dax` - Measurement patterns
- `../templates/health-check-structure.md` - Page layout guide

---

**Next**: Review templates for how to structure your dashboard pages.
