import streamlit as st
import pandas


st.set_page_config(layout="wide")

col1, col2 = st.columns(2)
with col1:
    st.image("images/myphoto2.png")

with col2:
    st.title("Krrish Jain")
    content = """
     I'm Krrish Jain, a passionate student with a strong interest in coding and building real-world applications.
I’m currently learning web development with Python and always eager to expand my skills through hands-on projects and internships.
Looking for opportunities to grow, contribute, and turn ideas into working solutions.
    """
    st.info(content)

content2 = """
Below you can find some of the apps i have built in python. Feel free to contact me!
"""
st.write(content2)

col3, empty_col, col4 = st.columns([1.5,0.5,1.5])
df = pandas.read_csv("data.csv", sep=";")

with col3:
    for index,row in df[:10].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("images/" + row["image"])
        st.write(f"[source Code]({row['url']})")

with col4:
    for index,row in df[10:].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("images/" + row["image"])
        st.write(f"[Source Code]({row['url']})")
