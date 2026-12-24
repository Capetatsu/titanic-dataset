import os
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Titanic Explorer", layout="wide")

st.title("Titanic Dataset Explorer")
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "Titanic-Dataset.csv"), encoding='utf-8')

col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", df.shape[0])
col2.metric("Total Columns", df.shape[1])
col3.metric("Total Missing Values", int(df.isnull().sum().sum()))

st.divider()

st.subheader("Data Preview")
num_rows = st.slider("Select number of rows to preview:", min_value=1, max_value=50, value=5)

col_head, col_tail = st.columns(2)
with col_head:
    if st.button("Show Head (Top Rows)"):
        st.write(f"First {num_rows} rows:")
        st.dataframe(df.head(num_rows))

with col_tail:
    if st.button("Show Tail (Bottom Rows)"):
        st.write(f"Last {num_rows} rows:")
        st.dataframe(df.tail(num_rows))

if st.checkbox("Show Full Dataset"):
    st.dataframe(df)

st.divider()

st.subheader("Dataset Analysis")

analysis_option = st.selectbox(
    "Choose an analysis option:",
    ["Head", "Tail", "Sample", "Shape", "Info", "Describe", "Complete Description",
     "Columns", "Data Types", "Missing Values", "Total Null Values", "Duplicates", "Unique Values"]
)

if analysis_option == "Head":
    st.write(df.head(num_rows))
elif analysis_option == "Tail":
    st.write(df.tail(num_rows))
elif analysis_option == "Sample":
    st.write(df.sample(num_rows))
elif analysis_option == "Shape":
    st.write(df.shape)
elif analysis_option == "Info":
    import io
    buf = io.StringIO()
    df.info(buf=buf)
    st.text(buf.getvalue())
elif analysis_option == "Describe":
    st.write(df.describe())
elif analysis_option == "Complete Description":
    st.write(df.describe(include='all'))
elif analysis_option == "Columns":
    st.write(df.columns.tolist())
elif analysis_option == "Data Types":
    st.write(df.dtypes)
elif analysis_option == "Missing Values":
    st.write(df.isnull().sum())
elif analysis_option == "Total Null Values":
    st.write(int(df.isnull().sum().sum()))
elif analysis_option == "Duplicates":
    st.write(int(df.duplicated().sum()))
elif analysis_option == "Unique Values":
    st.write(df.nunique())

st.divider()

st.subheader("Column Explorer")
selected_col = st.selectbox("Select a column to inspect:", df.columns)

st.write(f"Unique values in **{selected_col}**: {df[selected_col].nunique()}")

st.bar_chart(df[selected_col].value_counts().head(15))