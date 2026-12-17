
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


# Configure OpenAI API

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("Add OPENAI_API_KEY to a .env file. See README.md")
    st.stop()

client = OpenAI(api_key=api_key)

model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
