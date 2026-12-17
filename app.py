
# Import required libraries

import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


# Load environment variables and configure Streamlit page

load_dotenv()

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My AI Chatbot")

st.caption(
    "A beginner project using Python, Streamlit, and an LLM API."
)
