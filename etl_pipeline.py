import pandas as pd

def run_etl():
    # EXTRACT
    df = pd.read_csv("source_sales.csv")
    print(f"Source Rows: {len(df)}")

    # TRANSFORM - Same logic as PySpark in Databricks
    df = df.drop_duplicates()
    df = df.dropna(subset=['customer','order_date','quantity'])
    df['total_amount'] = df['quantity'] * df['price']
    df['order_date'] = pd.to_datetime(df['order_date'])

    # LOAD
    df.to_csv("target_sales_clean.csv", index=False)
    print(f"Target Rows: {len(df)}")
    print("ETL Completed - Loaded to Target")
    return df

if __name__ == "__main__":
    run_etl()