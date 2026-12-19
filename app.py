import pandas as pd
import streamlit as st
from analytics import prepare,summarize
st.set_page_config(page_title="Business Analytics",layout="wide")
st.title("Business Analytics Dashboard")
upload=st.file_uploader("Upload orders CSV",type="csv")
try:
    data=prepare(pd.read_csv(upload if upload is not None else "orders.csv"))
    if data.empty:
        st.info("No rows to analyze");st.stop()
    dates=st.date_input("Date range",[pd.to_datetime(data.date).min().date(),pd.to_datetime(data.date).max().date()])
    if len(dates)==2:
        data=data[(data.date>=dates[0].isoformat()) & (data.date<=dates[1].isoformat())]
    options=["All categories"]+sorted(data.category.unique().tolist())
    category=st.selectbox("Category",options)
    kpi,monthly,categories=summarize(data,None if category=="All categories" else category)
    for col,(key,value) in zip(st.columns(4),kpi.items()):
        col.metric(key.title(),f"{value:,.2f}" if key in ("revenue","profit") else f"{value:,.0f}")
    st.subheader("Monthly revenue and profit")
    st.line_chart(monthly.set_index("month"))
    st.subheader("Category performance")
    st.bar_chart(categories.set_index("category"))
    st.download_button("Export monthly report",monthly.to_csv(index=False),"monthly_report.csv","text/csv")
except (ValueError,KeyError,TypeError) as exc:
    st.error(str(exc))
