# Save this file as app.py
import streamlit as st
import pdfplumber
import pandas as pd
from io import BytesIO

st.set_page_config(page_title="PDF Table Extractor", layout="centered")

st.title("📄 PDF Table Extractor")
st.write("Upload a PDF file and extract tables into an Excel file.")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with pdfplumber.open(uploaded_file) as pdf:
        all_tables = []
        for i, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for table in tables:
                df = pd.DataFrame(table[1:], columns=table[0])
                df['Page'] = i + 1  # Add page number
                all_tables.append(df)

    if all_tables:
        combined_df = pd.concat(all_tables, ignore_index=True)

        st.write("✅ Extracted Table Preview:")
        st.dataframe(combined_df)

        # Download Excel
        output = BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            combined_df.to_excel(writer, index=False, sheet_name='Extracted')
        st.download_button(
            label="📥 Download as Excel",
            data=output.getvalue(),
            file_name="pdf_tables.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.warning("No tables found in the uploaded PDF.")
