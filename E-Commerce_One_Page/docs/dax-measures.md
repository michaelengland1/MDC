# DAX Measures for E-Commerce One Page Dashboard

## Date table
```dax
Date = CALENDAR(DATE(2024,1,1), DATE(2025,12,31))
```

## Core measures
```dax
Total Revenue = SUM(Transactions[Net_Sales])

Total Cost = BLANK()

Profit =
IF(
    ISBLANK([Total Cost]),
    BLANK(),
    [Total Revenue] - [Total Cost]
)

Total Orders = DISTINCTCOUNT(Transactions[Order_ID])

Average Order Value = DIVIDE([Total Revenue], [Total Orders])

Total Units Sold = SUM(Transactions[Quantity])

Discount Amount = SUM(Transactions[Discount_Amount])

Shipping Amount = SUM(Transactions[Shipping_Amount])

Tax Amount = SUM(Transactions[Tax_Amount])

Refund Amount = SUM(Transactions[Refund_Amount])

Refunded Orders =
CALCULATE(
    DISTINCTCOUNT(Transactions[Order_ID]),
    Transactions[Is_Returned] = TRUE()
)

Refund Rate = DIVIDE([Refunded Orders], [Total Orders])
```

## Profit note
- `Profit` requires a real cost field or a related cost table.
- In the current sample model, `Total Cost` is left as `BLANK()` so visuals do not show a misleading profit value.
- If you later add a column such as `Transactions[Cost_Amount]`, update the measure to `Total Cost = SUM(Transactions[Cost_Amount])`.

## Trend measures
```dax
Revenue YTD = TOTALYTD([Total Revenue], 'Date'[Date])

Revenue MoM % =
VAR CurrentRevenue = [Total Revenue]
VAR PreviousRevenue =
    CALCULATE([Total Revenue], PREVIOUSMONTH('Date'[Date]))
RETURN
    DIVIDE(CurrentRevenue - PreviousRevenue, PreviousRevenue)

Revenue YoY % =
VAR CurrentRevenue = [Total Revenue]
VAR PreviousRevenue =
    CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))
RETURN
    DIVIDE(CurrentRevenue - PreviousRevenue, PreviousRevenue)

Orders YTD = TOTALYTD([Total Orders], 'Date'[Date])
```

## Customer and retention measures
```dax
First Order Customers =
CALCULATE(
    DISTINCTCOUNT(Transactions[Customer_ID]),
    Transactions[Is_First_Order] = TRUE()
)

Orders per Customer =
CALCULATE([Total Orders], ALLEXCEPT(Transactions, Transactions[Customer_ID]))

Repeat Order Customers =
CALCULATE(
    DISTINCTCOUNT(Transactions[Customer_ID]),
    FILTER(VALUES(Transactions[Customer_ID]), [Orders per Customer] > 1)
)
```

## Drill-through measures
```dax
Customer Revenue =
CALCULATE([Total Revenue], ALLEXCEPT(Transactions, Transactions[Customer_ID]))

Customer Orders =
CALCULATE([Total Orders], ALLEXCEPT(Transactions, Transactions[Customer_ID]))

Customer AOV = DIVIDE([Customer Revenue], [Customer Orders])

Customer Refund Rate =
DIVIDE(
    CALCULATE([Refunded Orders], ALLEXCEPT(Transactions, Transactions[Customer_ID])),
    [Customer Orders]
)

Product Revenue =
CALCULATE([Total Revenue], ALLEXCEPT(Transactions, Transactions[Product_ID]))

Product Units Sold =
CALCULATE([Total Units Sold], ALLEXCEPT(Transactions, Transactions[Product_ID]))

Product Average Price = DIVIDE([Product Revenue], [Product Units Sold])

Order Revenue =
CALCULATE([Total Revenue], ALLEXCEPT(Transactions, Transactions[Order_ID]))

Order Net Sales =
CALCULATE([Total Revenue], ALLEXCEPT(Transactions, Transactions[Order_ID]))

Order Quantity =
CALCULATE([Total Units Sold], ALLEXCEPT(Transactions, Transactions[Order_ID]))

Order Discount =
CALCULATE([Discount Amount], ALLEXCEPT(Transactions, Transactions[Order_ID]))
```
