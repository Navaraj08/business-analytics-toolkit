# Power BI DAX Measures Cheat Sheet

Assume a standard star schema with `fact_sales` and calendar table `dim_date[date]`.

---

## Core Financial KPIs

```dax
Total Revenue = SUM(fact_sales[net_sales])

Total Cost = SUM(fact_sales[cost_amount])

Gross Profit = [Total Revenue] - [Total Cost]

Gross Margin % = DIVIDE([Gross Profit], [Total Revenue], 0)

Discount Rate % =
DIVIDE(
    SUM(fact_sales[discount_amount]),
    SUM(fact_sales[gross_sales]),
    0
)

Average Order Value =
DIVIDE(
    [Total Revenue],
    DISTINCTCOUNT(fact_sales[order_id]),
    0
)
```

---

## Time Intelligence

```dax
Revenue PY =
CALCULATE(
    [Total Revenue],
    SAMEPERIODLASTYEAR(dim_date[date])
)

Revenue YoY $ = [Total Revenue] - [Revenue PY]

Revenue YoY % =
DIVIDE([Revenue YoY $], [Revenue PY], BLANK())

Revenue YTD =
TOTALYTD([Total Revenue], dim_date[date])

Rolling 3M Revenue =
CALCULATE(
    [Total Revenue],
    DATESINPERIOD(dim_date[date], MAX(dim_date[date]), -3, MONTH)
)
```

---

## Ranking & Contribution %

```dax
% of Total Revenue =
DIVIDE(
    [Total Revenue],
    CALCULATE([Total Revenue], ALLSELECTED(dim_product[category])),
    0
)

Product Rank by Revenue =
RANKX(
    ALLSELECTED(dim_product[product_name]),
    [Total Revenue],
    ,
    DESC,
    DENSE
)
```
