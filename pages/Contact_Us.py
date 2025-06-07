import streamlit as st
from streamlit import button

st.header("Contact Us")

with st.form(key= "email_form"):
    user_email = st.text_input("Your Email address")
    message = st.text_area("Your message")
    button = st.form_submit_button("Submit")
    if button:
        print(button)