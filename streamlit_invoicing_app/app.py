
import streamlit as st
from db.setup import create_db
from auth.auth import login_form, signup_form, logout_button
from modules.clients import client_management
from modules.invoices import invoice_management
from modules.payments import payment_management
from modules.expenses import expense_management
from modules.tax import tax_estimation
from modules.dashboard import dashboard

st.set_page_config(page_title="Invoicing & Expense Manager", layout="wide")
st.title("Invoicing & Expense Management App")

# Ensure DB is created
create_db()

menu = ["Login", "Sign Up", "Clients", "Invoices", "Payments", "Expenses", "Tax Estimation", "Dashboard"]
choice = st.sidebar.selectbox("Navigation", menu)

if "user" not in st.session_state and choice not in ["Login", "Sign Up"]:
	st.warning("Please login to continue.")
	login_form()
elif choice == "Login":
	login_form()
elif choice == "Sign Up":
	signup_form()
else:
	logout_button()
	if choice == "Clients":
		client_management()
	elif choice == "Invoices":
		invoice_management()
	elif choice == "Payments":
		payment_management()
	elif choice == "Expenses":
		expense_management()
	elif choice == "Tax Estimation":
		tax_estimation()
	elif choice == "Dashboard":
		dashboard()
