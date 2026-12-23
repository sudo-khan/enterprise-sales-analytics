import pandas as pd


def test_order_null_and_uniqueness_contracts():
    df_orders = pd.read_csv("data/fact_sales_orders.csv")
    assert df_orders["order_id"].is_unique, "Duplicate order_id found."
    assert df_orders["order_id"].isna().sum() == 0, "Null order IDs found."
    assert df_orders["net_revenue"].isna().sum() == 0, "Null revenue values found."


def test_dimension_referential_integrity():
    df_orders = pd.read_csv("data/fact_sales_orders.csv")
    df_customers = pd.read_csv("data/dim_customers.csv")
    df_products = pd.read_csv("data/dim_products.csv")
    df_reps = pd.read_csv("data/dim_sales_reps.csv")

    assert set(df_orders["customer_id"]).issubset(set(df_customers["customer_id"])), "Foreign key violation in customer_id."
    assert set(df_orders["product_id"]).issubset(set(df_products["product_id"])), "Foreign key violation in product_id."
    assert set(df_orders["sales_rep_id"]).issubset(set(df_reps["sales_rep_id"])), "Foreign key violation in sales_rep_id."


def test_financial_business_bounds():
    df_orders = pd.read_csv("data/fact_sales_orders.csv")
    assert (df_orders["net_revenue"] >= 0).all(), "Negative net revenue detected."
    assert (df_orders["quantity"] > 0).all(), "Zero or negative quantity found."
    assert (df_orders["gross_revenue"] >= df_orders["net_revenue"]).all(), "Net revenue exceeded gross revenue."
