#python3!
import pandas as pd

# path raw files
path = {
    
    "order_items":"P:\ShopSense\\raw\order_items.csv",
    "orders_2024":"P:\ShopSense\\raw\orders_2024.csv",
    "orders_2025": "P:\ShopSense\\raw\orders_2025.csv",
    "store_master":"P:\ShopSense\\raw\store_master.xlsx"
}

# Read and load Customers and Products data

StoreMaster = pd.read_excel(path["store_master"],sheet_name=None)
Customers = StoreMaster["Customers"]
Products = StoreMaster["Products"]


# Read and load Orders data

orders2024 = pd.read_csv(path["orders_2024"])
orders2025 = pd.read_csv(path["orders_2025"])
Orders = pd.concat([orders2024 ,orders2025],ignore_index=True)
Orders.to_csv("P:\ShopSense\\raw\orders.csv")
OrderItems = pd.read_csv(path["order_items"])
