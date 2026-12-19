import pandas as pd
import numpy as np 
from loader import load_store_master , load_order_items , load_orders

# cleaning-Customers

def CustomersClean(Customers):
    df = Customers.copy()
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
    return df

# cleaning-products

def ProductsClean(Products):
    df = Products.copy()
        #first we should remove Products who doesn't have Product_id 
    df.dropna( subset="product_id" ,inplace=True)
# then we should fill the empty cells , Column by Column
    #product_name 
    df["product_name"] = df["product_name"].fillna(df["product_id"])
    # category
    df["category"] = df["category"].str.strip().str.title()
    # empty cost
    df["cost"] = df["cost"].fillna(np.nan)
# cleaning and remove duplicates 
    df.drop_duplicates( subset = "product_id" ,inplace= True)
    return df

def run_cleaning():
    customers, products = load_store_master()     
    customers = CustomersClean(customers)     
    products = ProductsClean(products)
    return customers, products

if __name__ == "__main__":
    run_cleaning()
