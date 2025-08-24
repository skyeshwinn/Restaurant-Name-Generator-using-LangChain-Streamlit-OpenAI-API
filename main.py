import streamlit as st
import langchain_helper

import os
from dotenv import load_dotenv

load_dotenv()

openai_key = os.getenv("openapi_key")

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox("Pick a cuisine", ("Indian", "Italian", "Mexican", "Thai", "Arabian", "American", "Chinese"))

if cuisine:
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)
    st.header(response['restaurant_name'].strip().strip('"').strip("'"))
    menu_items = response['menu_items'].strip().split(",")
    st.write("Menu Items")

    for item in menu_items:
        st.write(item.strip())
