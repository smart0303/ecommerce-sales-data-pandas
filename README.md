# Ecommerce Sales Data Cleaning and Analysis with Pandas

Clean a messy ecommerce sales dataset and compute revenue by product category.

## Project Structure

```
├── data/
│   └── sales.csv
├── notebooks/
│   └── sales_analysis.ipynb
├── scripts/
│   └── sales_analysis.py
└── README.md
```

## Dataset Issues

- Missing price values
- Duplicate rows
- Negative prices
- Inconsistent category names (e.g. `electronics` vs `Electronics`)

## Cleaning Steps

1. Normalize category names with `.str.title()`
2. Drop rows with missing prices
3. Remove rows with non-positive prices
4. Remove duplicate rows (same sale recorded under a different `order_id`)
5. Compute revenue as `quantity × price`

## Setup

```bash
pip install pandas
```

## Run Analysis

```bash
python scripts/sales_analysis.py
```

Or open `notebooks/sales_analysis.ipynb` in Jupyter.

## Expected Output: Revenue by Category

| Category    | Revenue |
|-------------|---------|
| Electronics | 1500    |
| Furniture   | 450     |
| Kitchen     | 100     |
| Office      | 45      |
