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
    log_issue("customers","missing city",empCCITY , "filled with unknown","fill empty cell")    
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
#============================================================================================
#cleaning-Orders_All

def count_spelling_variants(raw):
    # rows whose spelling differs from the most common spelling of the same value
    raw = raw.dropna()
    clean = raw.str.strip().str.lower()
    main = raw.groupby(clean).agg(lambda s: s.value_counts().index[0])
    return int((raw != clean.map(main)).sum())

def OrdersAllClean(df, customers=None):
    df = df.copy()
# ids: remove extra spaces
    for col in ["order_id", "customer_id"]:
        stripped = df[col].astype(str).str.strip()
        spaceID = (stripped != df[col]).sum()
        log_issue("orders", col + " has extra spaces", spaceID, "stripped", "same id must look the same in every table")
#===loging for ids with extra spaces
        df[col] = stripped

# ids: check the format (flag only)
    badOID = ~df["order_id"].str.fullmatch(r"O\d{6}")
    log_issue("orders","order_id wrong format",badOID.sum(),"kept, flagged only","expected O + 6 digits")
    badCID = ~df["customer_id"].str.fullmatch(r"C\d{5}")
    log_issue("orders","customer_id wrong format",badCID.sum(),"kept, flagged only","expected C + 5 digits")
#===loging for wrong id format

# order_date: two formats, parse each one with an explicit format
    raw = df["order_date"].astype(str).str.strip()
    hasSlash = raw.str.contains("/", na=False)
    log_issue("orders","date in dd/mm/yyyy format",hasSlash.sum(),"parsed with explicit format","unify to one datetime type")
#===loging for dd/mm/yyyy dates
    isoDate = pd.to_datetime(raw.where(~hasSlash), format="%Y-%m-%d", errors="coerce")
    dmyDate = pd.to_datetime(raw.where(hasSlash), format="%d/%m/%Y", errors="coerce")
    df["order_date"] = isoDate.fillna(dmyDate)
    badDate = df["order_date"].isna().sum()
    log_issue("orders","unparseable date",badDate,"left as NaT","no known format matched")
#===loging for unparseable dates
    outDate = (df["order_date"] < "2020-01-01") | (df["order_date"] > pd.Timestamp.today())
    log_issue("orders","date out of plausible range",outDate.sum(),"kept, flagged only","before 2020 or in the future")
#===loging for dates out of range

# status and payment_method: strip + lowercase
    for col in ["status", "payment_method"]:
        varO = count_spelling_variants(df[col])
        log_issue("orders", col + " inconsistent spelling", varO, "strip + lowercase", "same value written in different ways")
#===loging for inconsistent spelling
        df[col] = df[col].str.strip().str.lower()

# payment_method: empty cells
    empPAY = df["payment_method"].isna().sum()
    log_issue("orders","missing payment_method",empPAY,"filled with unknown","keep orders; revenue unaffected")
#===loging for missing payment_method
    df["payment_method"] = df["payment_method"].fillna("unknown")

# status: only 3 values are allowed (flag only)
    wrongStatus = ~df["status"].isin({"completed", "cancelled", "returned"})
    log_issue("orders","unexpected status value",wrongStatus.sum(),"kept, flagged only","needs manual review")
#===loging for unexpected status

# cleaning and remove duplicates
    dupO = df.duplicated(subset="order_id").sum()
    log_issue("orders","duplicate order_id",dupO,"dropped (kept first)","same order recorded twice")
#===loging for duplicated order
    df.drop_duplicates(subset="order_id", keep="first", inplace=True)

# customers: registered or not (flag only, do not drop)
    if customers is not None:
        df["customer_known"] = df["customer_id"].isin(customers["customer_id"])
        unknownC = (~df["customer_known"]).sum()
        log_issue("orders","customer_id not in customers table",unknownC,"kept, flagged customer_known=False","revenue is real; customer analysis must skip them")
#===loging for unregistered customers
    return df

#=============================================================================================
def run_cleaning():
    quality_log.clear()
#---------load data   
    customers, products = load_store_master()     
    OrdersAll = load_orders()
#---------call cleaner func 
    customers = CustomersClean(customers)     
    products = ProductsClean(products)
    OrdersAll = OrdersAllClean(OrdersAll , customers)
    Olog(PROCESSED / "Olog.csv")
    return customers, products , OrdersAll
    

if __name__ == "__main__":
    run_cleaning()
