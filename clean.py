import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Book Data Dashboard", layout="wide")

st.title("📚 Interactive Book Data Dashboard")

# Load your CSV automatically
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_data.csv")

df = load_data()

st.success("✔ Data Loaded Successfully!")

# --- DATA PREVIEW ---
st.subheader("🔍 Data Preview")
st.dataframe(df.head(), use_container_width=True)

# --- SUMMARY ---
st.subheader("📌 Summary Statistics")
numeric_summary = df.select_dtypes(include="number").describe().T
st.dataframe(numeric_summary, use_container_width=True)

st.divider()

# --- CHART TYPE SELECTION ---
st.subheader("📈 Visualizations")

chart_type = st.selectbox(
    "Select a Visualization Type:",
    [
        "Bar Chart",
        "Line Chart",
        "Histogram",
        "Scatter Plot",
        "Pie Chart",
        "Box Plot"
    ]
)

numeric_cols = df.select_dtypes(include="number").columns.tolist()
category_cols = df.select_dtypes(include="object").columns.tolist()

# === BAR CHART ===
if chart_type == "Bar Chart":
    col = st.selectbox("Select Numeric Column:", numeric_cols)
    fig = px.bar(df, y=col, title=f"Bar Chart of {col}")
    st.plotly_chart(fig, use_container_width=True)

# === LINE CHART ===
elif chart_type == "Line Chart":
    col = st.selectbox("Select Numeric Column:", numeric_cols)
    fig = px.line(df, y=col, title=f"Line Chart of {col}")
    st.plotly_chart(fig, use_container_width=True)

# === HISTOGRAM ===
elif chart_type == "Histogram":
    col = st.selectbox("Select Numeric Column:", numeric_cols)
    fig = px.histogram(df, x=col, nbins=20, title=f"Histogram of {col}")
    st.plotly_chart(fig, use_container_width=True)

# === SCATTER ===
elif chart_type == "Scatter Plot":
    x = st.selectbox("X Axis:", numeric_cols)
    y = st.selectbox("Y Axis:", numeric_cols)
    fig = px.scatter(df, x=x, y=y, title=f"{x} vs {y}")
    st.plotly_chart(fig, use_container_width=True)

# === PIE ===
elif chart_type == "Pie Chart":
    col = st.selectbox("Select Category Column:", category_cols)
    pie_data = df[col].value_counts().reset_index()
    pie_data.columns = [col, "Count"]
    fig = px.pie(pie_data, values="Count", names=col, title=f"Pie Chart of {col}")
    st.plotly_chart(fig, use_container_width=True)

# === BOX ===
elif chart_type == "Box Plot":
    col = st.selectbox("Select Numeric Column:", numeric_cols)
    fig = px.box(df, y=col, title=f"Box Plot of {col}")
    st.plotly_chart(fig, use_container_width=True)

