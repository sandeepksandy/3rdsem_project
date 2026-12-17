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

# Accept any of these names, so renaming for GitHub Pages (index.html)
# or a duplicate download name (website (1).html) still works on Streamlit.
here = Path(__file__).parent
html_file = next(
    (here / name for name in ("index.html", "website.html", "website (1).html")
     if (here / name).exists()),
    None,
)

if html_file is None:
    st.error("Website file missing. Upload index.html in the same folder as app.py.")
else:
    html = html_file.read_text(encoding="utf-8")
    components.html(html, height=2400, scrolling=True)
