import pandas as pd
import numpy as np 
from loader import load_store_master , load_order_items , load_orders
from config import PROCESSED
#------------------------------------------------------------------------------------
# log functions

quality_log = []
def log_issue(table , issue , rows , action , reason):

    quality_log.append({
        "table":table,
        "issue":issue,
        "rows_affected":int(rows),
        "action":action,
        "reason":reason,
    })

def Olog(path):
    pd.DataFrame(quality_log).to_csv(path,index=False)

#===========================================================================================
# cleaning-Customers

def CustomersClean(df):
    df = df.copy()
        #first we should remove Customers who doesn't have customer_id
    #===loging for missing id
    empCID = df["customer_id"].isna().sum()
    log_issue("customers","empty id",empCID, "dropped","No id no info")

    df.dropna(subset="customer_id",inplace=True)

# then we should fill the empty cells , Column by Column    
#name  
    empCNAME= df["name"].isna().sum()
    log_issue("customers","missing name",empCNAME,"filled with Cid","name not used in analysis")
#===loging for missing customers name
    df["name"] = df["name"].fillna(df["customer_id"])

#city
    empCCITY = df["city"].isna().sum()
    log_issue("customers","missing city",empCNAME , "filled with unknown","fill empty cell")    
#===loging for missing customers city    
    df["city"] = df["city"].str.strip().str.title().fillna("unknown")
    
#wrong age 
    wAGE = (df["age"]<18)|(df["age"]>100)
    log_issue("customers","invalid age",wAGE.sum(),"set to NaN","age outside 18-100")
#===loging for outside ages
    df.loc[df["age"]>100 , "age"] = np.nan
    df.loc[df["age"] < 18 , "age"] = np.nan

# cleaning and remove duplicates 
    dupC = df.duplicated(subset="customer_id").sum()
    log_issue("customers","duplicate customer",dupC ,"dropped","same customer id repeated")
#===loging for duplicated customer 
    df.drop_duplicates(subset="customer_id",inplace= True)
    return df
#==========================================================================================
# cleaning-products

def ProductsClean(df):
    df = df.copy()
#first we should remove Products who doesn't have Product_id 
    empPID = df["product_id"].isna().sum()
    log_issue("products","missing id",empPID,"dropped","Unknown product")
#===loging for missing products_id    
    df.dropna( subset="product_id" ,inplace=True)

# then we should fill the empty cells , Column by Column
#product_name 
    empCNAME= df["product_name"].isna().sum()
    log_issue("products","missing name",empCNAME,"filled with Cid","name not used in analysis")
#===loging for missing products name
    df["product_name"] = df["product_name"].fillna(df["product_id"])

#category
    df["category"] = df["category"].str.strip().str.title()
    # empty cost

# cleaning and remove duplicates 
    dupP = df.duplicated(subset="product_id").sum()
    log_issue("products","duplicate product",dupP ,"dropped","same product id repeated")
#===loging for duplicated product 
    df.drop_duplicates( subset = "product_id" ,inplace= True)
    return df

#============================================================================================
#cleaning-Orders_All
def OrdersAllClean(df):
    df = df.copy()
    


def run_cleaning():
    quality_log.clear()
#---------load data   
    customers, products = load_store_master()     
    OrdersAll = load_orders()
#---------call cleaner func 
    customers = CustomersClean(customers)     
    products = ProductsClean(products)
    OrdersAll = OrdersAllClean(OrdersAll)
    Olog(PROCESSED / "Olog.csv")
    return customers, products

if __name__ == "__main__":
    run_cleaning()
