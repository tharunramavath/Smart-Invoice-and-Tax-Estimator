# modules/dashboard.py
import streamlit as st
from db.setup import get_session
from db.models import Invoice, Payment, Expense
import pandas as pd
import plotly.express as px

def dashboard():
    st.header("Dashboard & Insights")
    session = get_session()

    # Revenue Trends
    st.subheader("Revenue Trends")
    invoices = session.query(Invoice).all()
    if invoices:
        df = pd.DataFrame([{"date": i.due_date, "amount": i.amount, "status": i.status} for i in invoices])
        st.line_chart(df.set_index("date")["amount"])
    else:
        st.info("No invoices for revenue trends.")

    # Expenses
    st.subheader("Expenses")
    expenses = session.query(Expense).all()
    if expenses:
        df = pd.DataFrame([{"date": e.date, "amount": e.amount, "category": e.category} for e in expenses])
        st.bar_chart(df.set_index("date")["amount"])
    else:
        st.info("No expenses data.")

    # Outstanding Payments
    st.subheader("Outstanding Payments")
    unpaid = [i for i in invoices if i.status != "paid"]
    if unpaid:
        st.dataframe([{"ID": i.id, "Amount": i.amount, "Due Date": i.due_date} for i in unpaid])
    else:
        st.success("No outstanding payments!")
