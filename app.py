import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Student task dashboard",
)
html_file = Path("index.html").read_text(encoding="utf-8")
st.components.v1.html(html_file, height=1000, scrolling=True)