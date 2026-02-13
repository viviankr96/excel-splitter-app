import streamlit as st
import pandas as pd
import zipfile
from io import BytesIO

st.title("📊 Excel Splitter App")

uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    column = st.selectbox("Select column to split by", df.columns)

    if st.button("Split File"):
        grouped = df.groupby(column)

        zip_buffer = BytesIO()

        with zipfile.ZipFile(zip_buffer, "w") as zip_file:
            for name, group in grouped:
                # Create Excel file in memory
                excel_buffer = BytesIO()
                group.to_excel(excel_buffer, index=False)
                excel_buffer.seek(0)

                file_name = f"{str(name)}.xlsx"
                zip_file.writestr(file_name, excel_buffer.read())

        zip_buffer.seek(0)

        st.success("Files created successfully!")

        st.download_button(
            label="📥 Download All Files (ZIP)",
            data=zip_buffer,
            file_name="split_files.zip",
            mime="application/zip"
        )
