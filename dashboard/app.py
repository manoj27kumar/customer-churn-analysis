#imports
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

#connect to mysql

engine = create_engine(
    "mysql+pymysql://root:root@localhost/customer_churn"
)

df = pd.read_sql("SELECT * FROM customers", engine)

#configure the page

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

#dashboard title 

st.title("📊 Customer Churn Analysis Dashboard")

st.markdown("Interactive dashboard built using SQL, Python, MySQL and Streamlit.")

#kpi cards

total_customers = len(df)
churned = (df["Churn"] == "Yes").sum()
active = (df["Churn"] == "No").sum()
churn_rate = round(churned / total_customers * 100, 2)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churned", churned)
col3.metric("Active", active)
col4.metric("Churn Rate", f"{churn_rate}%")

#side bar filters

st.sidebar.header("Filters")

contract = st.sidebar.multiselect(
    "Contract Type",
    options=df["Contract"].unique(),
    default=df["Contract"].unique()
)

gender = st.sidebar.multiselect(
    "Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)

#filter the data

filtered_df = df[
    (df["Contract"].isin(contract)) &
    (df["gender"].isin(gender))
]

#churn pie chart


fig = px.pie(
    filtered_df,
    names="Churn",
    title="Customer Churn Distribution"
)

st.plotly_chart(fig, use_container_width=True)

#contract bar chart 

fig = px.bar(
    filtered_df,
    x="Contract",
    color="Churn",
    title="Churn by Contract"
)

st.plotly_chart(fig, use_container_width=True)

#internet service 
fig = px.histogram(
    filtered_df,
    x="InternetService",
    color="Churn",
    barmode="group",
    title="Internet Service vs Churn"
)

st.plotly_chart(fig, use_container_width=True)

#monthly charges 

fig = px.box(
    filtered_df,
    x="Churn",
    y="MonthlyCharges",
    title="Monthly Charges by Churn"
)

st.plotly_chart(fig, use_container_width=True)

#tenure distribution

fig = px.histogram(
    filtered_df,
    x="tenure",
    color="Churn",
    nbins=30,
    title="Tenure Distribution"
)

st.plotly_chart(fig, use_container_width=True)

#business insights

st.header("Business Insights")

st.markdown("""
- Customers with month-to-month contracts have the highest churn.
- Customers with fiber optic internet show higher churn rates.
- Higher monthly charges are associated with increased churn.
- Customers with shorter tenure are more likely to leave.
""")

