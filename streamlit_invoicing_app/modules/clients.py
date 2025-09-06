# modules/clients.py
import streamlit as st
from db.setup import get_session
from db.models import Client

def client_management():
    st.header("Client Management")
    session = get_session()

    # Add new client
    with st.form("Add Client"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        address = st.text_area("Address")
        submitted = st.form_submit_button("Add Client")
        if submitted and name:
            client = Client(name=name, email=email, phone=phone, address=address)
            session.add(client)
            session.commit()
            st.success("Client added!")

    # List clients
    st.subheader("All Clients")
    clients = session.query(Client).all()
    if clients:
        st.dataframe([{"ID": c.id, "Name": c.name, "Email": c.email, "Phone": c.phone, "Address": c.address} for c in clients])
    else:
        st.info("No clients found.")
