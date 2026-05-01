import streamlit as st
import pandas as pd
import sqlite3
st.title("Vendor Backlog Dashboard")

# Connect to the SQLite database
conn = sqlite3.connect("vendor_dashboard.db")

# SQL Query

# Cell 5: Write SQL
query = """ 
Select 
    A.part_name,
    A.part_number,
    A.on_hand,
    A.backlog,
    A.vendor_id,
    B.vendor_name
From parts A
Join vendors B on A.vendor_id = B.vendor_id
"""
df = pd.read_sql_query(query,conn)
conn.close()

#Show the Table
st.subheader("Part with Backlog by Vendor")
st.dataframe(df, use_container_width=True)

#Show the bar
st.subheader("Part Vs Backlog Barchart")
st.bar_chart(df.set_index('part_number')['backlog'])


