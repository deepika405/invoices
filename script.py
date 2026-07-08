import streamlit as st
import subprocess

st.set_page_config(page_title="Invoice OCR Extractor")

st.title("Invoice OCR Extractor")

if st.button("Process Invoices"):
    result = subprocess.run(
        ["python", "invoice_extractor.py"],
        capture_output=True,
        text=True
    )

    st.text(result.stdout)

    if result.returncode == 0:
        st.success("Processing Completed!")
    else:
        st.error(result.stderr)