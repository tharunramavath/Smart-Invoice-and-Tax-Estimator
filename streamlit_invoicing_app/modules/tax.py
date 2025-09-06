# modules/tax.py
import streamlit as st
import requests

def tax_estimation():
    st.header("Tax Estimation Engine")
    country = st.selectbox("Country", ["India", "USA", "UK", "Other"])
    region = st.text_input("State/Region")
    amount = st.number_input("Amount", min_value=0.0)
    tax_rate = 0.0
    tax_breakdown = ""
    if st.button("Estimate Tax"):
        # Demo: Hardcoded rates. Replace with real API calls.
        if country == "India":
            tax_rate = 0.18  # 18% GST
            tax_breakdown = f"GST (18%): ₹{amount * tax_rate:.2f}"
        elif country == "USA":
            tax_rate = 0.07  # 7% Sales Tax
            tax_breakdown = f"Sales Tax (7%): ${amount * tax_rate:.2f}"
        elif country == "UK":
            tax_rate = 0.20  # 20% VAT
            tax_breakdown = f"VAT (20%): £{amount * tax_rate:.2f}"
        else:
            tax_rate = 0.10
            tax_breakdown = f"Tax (10%): {amount * tax_rate:.2f}"
        st.success(f"Total Tax: {amount * tax_rate:.2f}")
        st.write(tax_breakdown)
