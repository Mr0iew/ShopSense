#python3!
import pandas as pd
#path files
from config import PATHS , PROCESSED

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
        PROCESSED.mkdir(exist_ok=True)
        orders.to_csv(PATHS["orders_all"], index=False)
    return orders    
def load_order_items():
    return pd.read_csv(PATHS["order_items"])