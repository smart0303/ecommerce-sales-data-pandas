"""Clean ecommerce sales data and compute revenue insights."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sales.csv"


def load_sales(path: Path = DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path)


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned["category"] = cleaned["category"].str.strip().str.title()
    cleaned = cleaned.dropna(subset=["price"])
    cleaned = cleaned[cleaned["price"] > 0]

    duplicate_cols = [c for c in cleaned.columns if c != "order_id"]
    cleaned = cleaned.drop_duplicates(subset=duplicate_cols)

    cleaned["revenue"] = cleaned["quantity"] * cleaned["price"]
    return cleaned


def revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .rename(columns={"revenue": "Revenue"})
        .rename(columns={"category": "Category"})
        .sort_values("Revenue", ascending=False)
    )


def main() -> None:
    raw = load_sales()
    print("Raw data shape:", raw.shape)
    print()

    cleaned = clean_sales(raw)
    print("Cleaned data shape:", cleaned.shape)
    print(cleaned[["order_id", "product", "category", "quantity", "price", "revenue"]])
    print()

    revenue = revenue_by_category(cleaned)
    print("Revenue by Category")
    print(revenue.to_string(index=False))


if __name__ == "__main__":
    main()
