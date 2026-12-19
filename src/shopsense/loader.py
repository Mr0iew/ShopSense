#python3!
import pandas as pd

#path raw files
PATHS = {
    "order_items": r"P:\ShopSense\raw\order_items.csv",
    "orders_2024": r"P:\ShopSense\raw\orders_2024.csv",
    "orders_2025": r"P:\ShopSense\raw\orders_2025.csv",
    "orders_all": r"P:\ShopSense\raw\orders.csv",
    "store_master": r"P:\ShopSense\raw\store_master.xlsx",
}

# Read and load Customers and Products data

def load_store_master():
    sheets = pd.read_excel(PATHS["store_master"], sheet_name=None)
    return sheets["Customers"], sheets["Products"]

# Read and load Orders data

def load_orders(save_combined=False):
    o24 = pd.read_csv(PATHS["orders_2024"])
    o25 = pd.read_csv(PATHS["orders_2025"])
    orders = pd.concat([o24, o25], ignore_index=True)
    if save_combined:
        orders.to_csv(PATHS["orders_all"], index=False)
    return orders

def load_order_items():
    return pd.read_csv(PATHS["order_items"])