"""Pure analytics layer backed by parameterized SQLite queries."""
import sqlite3
import pandas as pd
REQUIRED = {"order_id","date","customer_id","category","revenue","cost"}

def prepare(frame):
    missing=REQUIRED-set(frame.columns)
    if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
    frame=frame.copy()
    frame["date"]=pd.to_datetime(frame["date"],errors="raise").dt.strftime("%Y-%m-%d")
    for col in ["revenue","cost"]:
        frame[col]=pd.to_numeric(frame[col],errors="raise")
        if frame[col].isna().any() or (frame[col]<0).any() or (~frame[col].map(lambda n: float("-inf")<n<float("inf"))).any():
            raise ValueError("Invalid monetary values")
    if frame[list(REQUIRED)].isna().any().any(): raise ValueError("Missing values")
    if frame.order_id.duplicated().any(): raise ValueError("Order IDs must be unique")
    return frame

def summarize(frame,category=None):
    frame=prepare(frame)
    with sqlite3.connect(":memory:") as db:
        frame.to_sql("orders",db,index=False)
        where=" WHERE category=?" if category is not None else ""
        params=[category] if category is not None else []
        headline=pd.read_sql_query("SELECT COUNT(*) orders, COUNT(DISTINCT customer_id) customers, COALESCE(SUM(revenue),0) revenue, COALESCE(SUM(revenue-cost),0) profit FROM orders"+where,db,params=params).iloc[0].to_dict()
        monthly=pd.read_sql_query("SELECT substr(date,1,7) month, SUM(revenue) revenue, SUM(revenue-cost) profit FROM orders"+where+" GROUP BY month ORDER BY month",db,params=params)
        categories=pd.read_sql_query("SELECT category,SUM(revenue) revenue,SUM(revenue-cost) profit FROM orders"+where+" GROUP BY category ORDER BY revenue DESC",db,params=params)
    return headline,monthly,categories
