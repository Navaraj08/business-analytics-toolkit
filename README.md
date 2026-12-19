# Business Analytics Toolkit

**Reusable templates, formulas, and code snippets for MBA Business Analytics coursework, case studies, and BI reporting.**

This repository serves as a living reference guide covering **Python**, **Power BI (DAX)**, and **Excel (Formulas, Power Query & VBA)** — built to speed up recurring analysis workflows and document best practices.

---

## Contents

| Module | File | What's Inside |
| :--- | :--- | :--- |
| **Python / Pandas** | [`python/eda_checklist.py`](python/eda_checklist.py) | Reusable data quality audit, missing-value check, numeric summary & outlier flagging |
| **Power BI / DAX** | [`powerbi/dax_measures.md`](powerbi/dax_measures.md) | Copy-paste measures for Revenue, Margin %, YoY Growth, Rolling 3M Avg & Pareto |
| **Excel & Power Query** | [`excel/formulas_and_powerquery.md`](excel/formulas_and_powerquery.md) | `XLOOKUP` / `SUMIFS` / `INDEX-MATCH`, variance bridge formulas & Power Query M snippets |
| **Excel VBA** | [`excel/vba_macros.md`](excel/vba_macros.md) | Safe boilerplate to refresh queries, export executive PDFs & auto-fit report sheets |

---

## Quick Usage (Python EDA Audit)

```python
import pandas as pd
from python.eda_checklist import run_eda_audit

df = pd.read_csv("your_dataset.csv")
run_eda_audit(df)
```

---

## Contribution Log / Upcoming Additions

- [ ] RFM Customer Segmentation helper (`python/rfm_segmentation.py`)
- [ ] Cohort Retention Matrix template (`python/cohort_analysis.py`)
- [ ] Power BI executive color theme JSON (`powerbi/executive_theme.json`)
- [ ] Financial KPI cheat sheet (LTV, CAC, Payback Period, ROAS, Contribution Margin)

---

<sub>Maintained by [Navaraj Sarma](https://github.com/Navaraj08) · MBA Candidate, Business Analytics</sub>
