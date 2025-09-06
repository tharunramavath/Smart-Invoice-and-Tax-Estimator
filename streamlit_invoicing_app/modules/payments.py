# modules/payments.py
import streamlit as st
from db.setup import get_session
from db.models import Payment, Invoice
from datetime import date

def payment_management():
    st.header("Payment Management")
    session = get_session()
    invoices = session.query(Invoice).all()
    invoice_map = {f"Invoice {i.id} (₹{i.amount})": i.id for i in invoices}

    # Add payment
    with st.form("Add Payment"):
        invoice_label = st.selectbox("Invoice", list(invoice_map.keys()))
        amount = st.number_input("Amount", min_value=0.0)
        payment_date = st.date_input("Payment Date", value=date.today())
        submitted = st.form_submit_button("Add Payment")
        if submitted:
            payment = Payment(invoice_id=invoice_map[invoice_label], amount=amount, date=payment_date)
            session.add(payment)
            # Mark invoice as paid if full amount
            invoice = session.query(Invoice).get(invoice_map[invoice_label])
            if amount >= invoice.amount:
                invoice.status = "paid"
            session.commit()
            st.success("Payment recorded!")

    # List payments
    st.subheader("All Payments")
    payments = session.query(Payment).all()
    if payments:
        st.dataframe([
            {"ID": p.id, "Invoice": p.invoice_id, "Amount": p.amount, "Date": p.date} for p in payments
        ])
    else:
        st.info("No payments found.")
