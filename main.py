import streamlit as st

st.set_page_config(layout="wide")

col1, col2 = st.columns(2)
with col1:
    st.image("images/myphoto2.png")

with col2:
    st.title("Krrish Jain")
    content = """
    Hey! i am krrish
    """
    st.info(content)