"""Reusable exploratory data analysis (EDA) audit utility for business datasets."""

import pandas as pd


def run_eda_audit(df: pd.DataFrame, max_categories: int = 10) -> dict:
    """Print and return a concise data-quality and summary audit."""
    n_rows, n_cols = df.shape
    duplicate_rows = int(df.duplicated().sum())

    missing_summary = pd.DataFrame(
        {
            "missing_count": df.isna().sum(),
            "missing_pct": (df.isna().mean() * 100).round(2),
            "dtype": df.dtypes.astype(str),
            "unique_values": df.nunique(dropna=True),
        }
    )

    print(f"Shape: {n_rows:,} rows x {n_cols} columns | Duplicate rows: {duplicate_rows:,}")
    print("\n--- Column Audit ---")
    print(missing_summary.to_string())

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    outlier_counts = {}
    if numeric_cols:
        print("\n--- Numeric Summary & IQR Outlier Check ---")
        stats = df[numeric_cols].describe().T[["mean", "std", "min", "25%", "50%", "75%", "max"]]
        for col in numeric_cols:
            q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
            iqr = q3 - q1
            if iqr > 0:
                lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                outlier_counts[col] = int(((df[col] < lower) | (df[col] > upper)).sum())
            else:
                outlier_counts[col] = 0
        stats["iqr_outliers"] = pd.Series(outlier_counts)
        print(stats.round(2).to_string())

    cat_cols = df.select_dtypes(include=["object", "string", "category"]).columns.tolist()
    if cat_cols:
        print("\n--- Top Categories ---")
        for col in cat_cols[:max_categories]:
            top = df[col].value_counts(dropna=False).head(3).to_dict()
            print(f"  {col}: {top}")

    return {
        "shape": (n_rows, n_cols),
        "duplicate_rows": duplicate_rows,
        "missing_summary": missing_summary,
        "iqr_outliers": outlier_counts,
    }


if __name__ == "__main__":
    sample = pd.DataFrame(
        {
            "customer_id": ["C01", "C02", "C03", "C04", "C05"],
            "region": ["North", "North", "South", "East", "West"],
            "revenue": [1200.0, 1350.0, None, 1180.0, 9500.0],
        }
    )
    run_eda_audit(sample)
