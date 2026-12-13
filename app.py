import sys
from pathlib import Path

import streamlit as st
from pypdf import PdfReader

sys.path.insert(0, str(Path(__file__).parent / "src"))
from carecrew import MODES, run_crew  # noqa: E402
from carecrew.config import DISCLAIMER  # noqa: E402

st.set_page_config(page_title="CareCrew-RAG", page_icon="🩺", layout="wide")
st.title("🩺 CareCrew-RAG")
st.caption("Multi-agent healthcare assistant powered by CrewAI + RAG")
st.warning(DISCLAIMER)

mode = st.sidebar.radio("Choose a service", list(MODES), format_func=lambda m: MODES[m][0])
text = ""

if mode == "report":
    up = st.file_uploader("Upload report (PDF or TXT)", type=["pdf", "txt"])
    if up:
        text = ("\n".join(p.extract_text() or "" for p in PdfReader(up).pages)
                if up.name.lower().endswith(".pdf") else up.read().decode("utf-8", "ignore"))
        with st.expander("Extracted text"):
            st.text(text[:3000])
else:
    text = st.text_area("Describe your symptoms / pain / concern", height=140)

if st.button("Ask CareCrew", type="primary") and text.strip():
    with st.spinner("Agents are working..."):
        try:
            st.markdown(run_crew(mode, text))
        except Exception as e:  # noqa: BLE001
            st.error(f"Something went wrong: {e}")
