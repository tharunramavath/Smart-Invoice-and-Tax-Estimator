# auth/auth.py
import streamlit as st
import streamlit_authenticator as stauth
from db.setup import get_session
from db.models import User
from sqlalchemy.exc import NoResultFound
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_user(username):
    session = get_session()
    try:
        user = session.query(User).filter_by(username=username).one()
        return user
    except NoResultFound:
        return None

def register_user(username, password, email):
    session = get_session()
    if get_user(username):
        return False, "Username already exists."
    hashed_pw = hash_password(password)
    user = User(username=username, password=hashed_pw, email=email)
    session.add(user)
    session.commit()
    return True, "User registered successfully."

def authenticate_user(username, password):
    user = get_user(username)
    if user and user.password == hash_password(password):
        return True
    return False

def login_form():
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if authenticate_user(username, password):
            st.session_state["user"] = username
            st.success(f"Welcome, {username}!")
        else:
            st.error("Invalid credentials.")

def signup_form():
    st.subheader("Sign Up")
    username = st.text_input("New Username")
    email = st.text_input("Email")
    password = st.text_input("New Password", type="password")
    if st.button("Sign Up"):
        ok, msg = register_user(username, password, email)
        if ok:
            st.success(msg)
        else:
            st.error(msg)

def logout_button():
    if st.button("Logout"):
        st.session_state.pop("user", None)
        st.success("Logged out.")
