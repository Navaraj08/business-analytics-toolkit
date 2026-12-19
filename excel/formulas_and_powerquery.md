# Excel Formulas & Power Query M Snippets

---

## Dynamic Lookup & Conditional Aggregation

```excel
// Robust lookup with fallback (Excel 365 / 2021+)
=XLOOKUP(A2, dim_product[product_id], dim_product[category], "Unmapped")

// Multi-criteria revenue sum
=SUMIFS(fact_sales[net_sales], fact_sales[region], G2, fact_sales[year], 2025)

// Safe Gross Margin %
=IFERROR((Actual_Revenue - Actual_Cost) / Actual_Revenue, 0)

// Budget vs. Actual Variance %
=IFERROR((Actual - Budget) / ABS(Budget), 0)
```

---

## Variance Status Flag

```excel
=IF(ABS(Variance_Pct) >= 0.10,
    IF(Variance_Pct > 0, "Favorable (Flag)", "Unfavorable (Flag)"),
    "On Track")
```

---

## Power Query M Snippets

### Standardize Text Columns
```powerquery
Table.TransformColumns(
    Source,
    {{"region", each Text.Proper(Text.Trim(_)), type text}}
)
```

### Add Year-Month Key from Date
```powerquery
Table.AddColumn(
    PreviousStep,
    "year_month",
    each Date.ToText([order_date], "yyyy-MM"),
    type text
)
```

### Replace Errors Safely in Numeric Column
```powerquery
Table.ReplaceErrorValues(PreviousStep, {{"discount_pct", 0}})
```
