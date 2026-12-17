import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Underground Water Level Prediction", layout="wide")

# Hide Streamlit header/footer/padding so website fills page
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: none !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).parent.joinpath("website.html").read_text(encoding="utf-8")
components.html(html, height=2400, scrolling=True)
