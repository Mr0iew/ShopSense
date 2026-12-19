import pandas as pd
import numpy as np 
from loader import load_store_master , load_order_items , load_orders

Customers,Products = load_store_master()



# cleaning-Customers

def CustomersClean(df):
        #first we should remove Customers who doesn't have customer_id
    df.dropna(subset="customer_id",inplace=True)
# then we should fill the empty cells , Column by Column
    #name 
    df["name"] = df["name"].fillna(df["customer_id"])
    # city 
    df["city"] = df["city"].str.strip().str.title().fillna("Unknown")
    # wrong age 
    df.loc[df["age"]>100 , "age"] = np.nan
    df.loc[df["age"] < 18 , "age"] = np.nan
# cleaning and remove duplicates 
    df.drop_duplicates(subset="customer_id",inplace= True)

CustomersClean(Customers)

