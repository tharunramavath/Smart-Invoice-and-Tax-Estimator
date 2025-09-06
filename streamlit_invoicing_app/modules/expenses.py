# modules/expenses.py
import streamlit as st
from db.setup import get_session
from db.models import Expense, User
from datetime import date
import pytesseract
from PIL import Image
import os

def expense_management():
    st.header("Expense Management (with OCR)")
    session = get_session()
    user_id = 1  # For demo, use first user. Replace with session user in production.

    # Add expense
    with st.form("Add Expense"):
        amount = st.number_input("Amount", min_value=0.0)
        expense_date = st.date_input("Date", value=date.today())
        category = st.text_input("Category")
        description = st.text_area("Description")
        receipt = st.file_uploader("Upload Receipt (Image)", type=["png", "jpg", "jpeg"])
        submitted = st.form_submit_button("Add Expense")
        receipt_path = None
        ocr_text = ""
        if submitted:
            if receipt:
                img = Image.open(receipt)
                ocr_text = pytesseract.image_to_string(img)
                receipt_path = f"static/receipt_{user_id}_{expense_date}.png"
                img.save(receipt_path)
            expense = Expense(user_id=user_id, amount=amount, date=expense_date, category=category, description=description, receipt_path=receipt_path)
            session.add(expense)
            session.commit()
            st.success("Expense added!")
            if ocr_text:
                st.write("**Extracted Text:**")
                st.code(ocr_text)

    # List expenses
    st.subheader("All Expenses")
    expenses = session.query(Expense).filter_by(user_id=user_id).all()
    if expenses:
        st.dataframe([
            {"ID": e.id, "Amount": e.amount, "Date": e.date, "Category": e.category, "Description": e.description} for e in expenses
        ])
    else:
        st.info("No expenses found.")
