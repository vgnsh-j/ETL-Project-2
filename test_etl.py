import pandas as pd
from etl_pipeline import run_etl

# Run ETL before tests
run_etl()

def test_row_count():
    target = pd.read_csv("target_sales_clean.csv")
    # Source 5 -> After cleaning should be 2
    assert len(target) == 2, "Row count mismatch!"

def test_no_nulls():
    target = pd.read_csv("target_sales_clean.csv")
    assert target['customer'].isnull().sum() == 0
    assert target['quantity'].isnull().sum() == 0

def test_no_duplicates():
    target = pd.read_csv("target_sales_clean.csv")
    assert target['order_id'].duplicated().sum() == 0, "Duplicates found!"

def test_total_amount_calculation():
    # SQL logic: quantity * price = total_amount
    target = pd.read_csv("target_sales_clean.csv")
    for _, row in target.iterrows():
        assert row['total_amount'] == row['quantity'] * row['price']

def test_powerbi_ready():
    # Power BI needs total > 0, no null region
    target = pd.read_csv("target_sales_clean.csv")
    assert (target['total_amount'] > 0).all()