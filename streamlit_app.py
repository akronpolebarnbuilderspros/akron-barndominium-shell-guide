"""Render the Akron barndominium shell planning guide."""

from base64 import b64encode
from pathlib import Path

import streamlit as st


APP_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Barndominium Shell Planning Near Akron, OH",
    layout="wide",
    initial_sidebar_state="collapsed",
)

guide = (APP_DIR / "guide.html").read_text(encoding="utf-8")
photo = b64encode((APP_DIR / "akron-barndominium-shell.webp").read_bytes()).decode("ascii")
st.html(guide.replace("%%HERO_IMAGE%%", f"data:image/webp;base64,{photo}"))
