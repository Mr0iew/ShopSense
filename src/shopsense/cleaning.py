import pandas as pd
import numpy as np 
from loader import load_store_master , load_order_items , load_orders

Customers,Products = load_store_master()



# cleaning-Customers

def CustomersClean():
        #first we should remove Customers who doesn't have customer_id
    Customers["customer_id"].dropna(inplace=True)
# then we should fill the empty cells , Column by Column
    #name 
    Customers["name"] = Customers["name"].fillna(Customers["customer_id"])
    # city 
    Customers["city"] = Customers["city"].fillna("Unkown")
    # wrong age 
    Customers.loc[Customers["age"]>75 , "age"] = None
    Customers.loc[Customers["age"] < 7 , "age"] = None
# cleaning and remove duplicates 
    Customers.drop_duplicates(inplace= True)

CustomersClean()

# cleaning-products

def ProductsClean():
        #first we should remove Products who doesn't have Product_id 
    Products["product_id"].dropna(inplace=True)
# then we should fill the empty cells , Column by Column
    #product_name 
    Products["product_name"] = Products["product_name"].fillna(Products["product_id"])
# cleaning and remove duplicates 
    Products.drop_duplicates(inplace= True)

ProductsClean()