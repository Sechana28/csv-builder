import streamlit as st
import pandas as pd
import json
import xml.etree.ElementTree as ET
from io import StringIO

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #1f4037, #99f2c8);
}

/* Main container styling */
.block-container {
    background-color: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
}

/* Title styling */
h1 {
    text-align: center;
    color: #1f4037;
    font-size: 40px;
}

/* Upload box styling */
[data-testid="stFileUploader"] {
    border: 2px dashed #1f4037;
    border-radius: 12px;
    padding: 20px;
    background-color: #f8f9fa;
}

/* Dataframe container */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

/* Download button */
.stDownloadButton button {
    background-color: #1f4037;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-size: 18px;
}

.stDownloadButton button:hover {
    background-color: #14532d;
}

/* Remove default top padding */
.css-18e3th9 {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

st.title("CSV Builder")
st.caption("Upload files and instantly convert them to CSV")

uploaded_file = st.file_uploader(
    "Upload a file",
    type=["csv", "xlsx", "xls", "json", "txt", "xml"]
)

def convert_to_dataframe(file, file_type):

    if file_type in ["xlsx", "xls"]:
        df = pd.read_excel(file)

    elif file_type == "csv":
        df = pd.read_csv(file)

    elif file_type == "json":
        data = json.load(file)
        df = pd.json_normalize(data)

    elif file_type == "txt":
        df = pd.read_csv(file, delimiter="|")

    elif file_type == "xml":
        tree = ET.parse(file)
        root = tree.getroot()

        rows = []
        for child in root:
            row = {}
            for item in child:
                row[item.tag] = item.text
            rows.append(row)

        df = pd.DataFrame(rows)

    else:
        st.error("Unsupported file type")
        return None

    return df


if uploaded_file:

    file_type = uploaded_file.name.split(".")[-1].lower()

    df = convert_to_dataframe(uploaded_file, file_type)

    if df is not None:

        st.subheader("Preview")
        st.dataframe(df.head())

        csv = df.to_csv(index=False).encode("utf-8")

        output_name = uploaded_file.name.rsplit(".", 1)[0] + ".csv"

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=output_name,
            mime="text/csv"
            )
