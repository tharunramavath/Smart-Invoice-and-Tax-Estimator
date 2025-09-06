# modules/invoices.py
import streamlit as st
from db.setup import get_session
from db.models import Invoice, Client
from fpdf import FPDF
from datetime import date
import os

def generate_invoice_pdf(invoice, client):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Invoice", ln=True, align="C")
    pdf.cell(200, 10, txt=f"Client: {client.name}", ln=True)
    pdf.cell(200, 10, txt=f"Amount: {invoice.amount}", ln=True)
    pdf.cell(200, 10, txt=f"Due Date: {invoice.due_date}", ln=True)
    pdf.cell(200, 10, txt=f"Status: {invoice.status}", ln=True)
    pdf_path = f"static/invoice_{invoice.id}.pdf"
    pdf.output(pdf_path)
    return pdf_path

def invoice_management():
    st.header("Invoice Management")
    session = get_session()
    clients = session.query(Client).all()
    client_names = {c.name: c.id for c in clients}


    # Create invoice
    if 'invoice_pdf_path' not in st.session_state:
        st.session_state['invoice_pdf_path'] = None
    if 'invoice_created' not in st.session_state:
        st.session_state['invoice_created'] = False

    with st.form("Create Invoice"):
        client_name = st.selectbox("Client", list(client_names.keys()))
        amount = st.number_input("Amount", min_value=0.0)
        due_date = st.date_input("Due Date", value=date.today())
        submitted = st.form_submit_button("Create Invoice")
        if submitted:
            invoice = Invoice(client_id=client_names[client_name], amount=amount, due_date=due_date)
            session.add(invoice)
            session.commit()
            pdf_path = generate_invoice_pdf(invoice, session.query(Client).get(invoice.client_id))
            invoice.pdf_path = pdf_path
            session.commit()
            st.session_state['invoice_pdf_path'] = pdf_path
            st.session_state['invoice_created'] = True
            st.success("Invoice created!")

    # Show download button after form submission and only once
    if st.session_state.get('invoice_created') and st.session_state.get('invoice_pdf_path'):
        with open(st.session_state['invoice_pdf_path'], "rb") as f:
            st.download_button("Download Invoice PDF", f, file_name=os.path.basename(st.session_state['invoice_pdf_path']))
        st.session_state['invoice_created'] = False

    # List invoices
    st.subheader("All Invoices")
    invoices = session.query(Invoice).all()
    if invoices:
        st.dataframe([
            {"ID": i.id, "Client": session.query(Client).get(i.client_id).name, "Amount": i.amount, "Due Date": i.due_date, "Status": i.status} for i in invoices
        ])
    else:
        st.info("No invoices found.")
