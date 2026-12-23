import streamlit as st
import sys
import os
import plotly.express as px

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.ai_engine import generate_ai_insights, ask_your_data
from modules.data_loader import load_dataset
from modules.data_cleaner import analyze_data_quality, clean_dataset
from modules.analyzer import analyze_dataset
from modules.visualizer import create_chart, recommend_charts

# Page configuration
st.set_page_config(
    page_title="DataPilot AI",
    page_icon="📊",
    layout="wide"
)

# Custom Professional Styling
st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #58A6FF;
    font-weight: 700;
}

h2, h3 {
    color: #E6EDF3;
}

.stMetric {
    background-color: #161B22;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #30363D;
}

div[data-testid="stMetricValue"] {
    color: #58A6FF;
}

</style>
""", unsafe_allow_html=True)

# Professional Sidebar

with st.sidebar:

    st.title("📊 DataPilot AI")

    st.caption("AI-Powered Data Analytics Platform")

    st.divider()

    st.subheader("🚀 Features")

    st.markdown("""
    - 📂 Dataset Upload
    - 📋 Data Preview
    - 🧹 Data Cleaning
    - 📊 Data Visualization
    - 📈 Statistical Analysis
    - 🤖 AI Insights
    - 💬 Ask Your Data
    - 📥 Download Reports
    """)

    st.divider()

    st.subheader("⚙️ Technology")

    st.write("🐍 Python")
    st.write("🎈 Streamlit")
    st.write("📊 Pandas & Plotly")
    st.write("🦙 Ollama Llama 3.2")

    st.divider()

    st.caption("DataPilot AI | Version 1.0")

# Professional Dashboard Header

st.markdown("""
<div style="
    background: linear-gradient(135deg, #161B22, #1F3A5F);
    padding: 30px;
    border-radius: 15px;
    border: 1px solid #30363D;
    margin-bottom: 25px;
">

<h1 style="color: #58A6FF; margin-bottom: 5px;">
    📊 DataPilot AI
</h1>

<h3 style="color: #E6EDF3;">
    Your Personal AI Data Analyst
</h3>

<p style="color: #B1BAC4; font-size: 16px;">
    Upload, analyze, visualize and understand your data
    with the power of Artificial Intelligence.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("## 📂 Upload Your Dataset")

st.markdown("""
<p style="color:#B1BAC4;">
    Select your CSV or Excel file to begin your data analysis.
</p>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Drag and drop your dataset here",
    type=["csv", "xlsx", "xls"],
    help="Supported formats: CSV, XLSX and XLS"
)

df = None
if uploaded_file is not None:

    try:
        df = load_dataset(uploaded_file)

        st.success("Dataset uploaded successfully!")

        # Dataset statistics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Rows", df.shape[0])

        with col2:
            st.metric("Total Columns", df.shape[1])

        with col3:
            st.metric("Missing Values", int(df.isnull().sum().sum()))

        # Dataset preview
        st.subheader("📋 Dataset Preview")
        st.dataframe(df.head(10), use_container_width=True)

        # Column information
        st.subheader("📊 Column Information")

        column_info = df.dtypes.astype(str).reset_index()
        column_info.columns = ["Column Name", "Data Type"]

        st.dataframe(column_info, use_container_width=True)

        # Data Quality Analysis
        st.divider()

        st.header("🧹 Data Quality Report")

        report, quality_info = analyze_data_quality(df)

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Duplicate Rows", report["duplicate_rows"])

        with col2:
            st.metric("Missing Values", report["missing_values"])

        st.subheader("Column-wise Data Quality")
        st.dataframe(quality_info, use_container_width=True)

        # Automated Data Analysis
        st.divider()

        st.header("📈 Statistical Data Analysis")

        analysis = analyze_dataset(df)

        if analysis is not None:

            st.dataframe(
                analysis,
                use_container_width=True
            )

        else:
            st.warning(
                "No numerical columns found in dataset."
            )
        # Interactive Data Visualization
        st.divider()

        st.header("📊 Interactive Data Visualization")

        chart_type = st.selectbox(
            "Select Chart Type",
            [
                "Bar Chart",
                "Line Chart",
                "Scatter Plot",
                "Histogram"
            ]
        )

        x_column = st.selectbox(
            "Select X-axis",
            df.columns.tolist()
        )

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if chart_type == "Histogram":

            fig = create_chart(
                df,
                chart_type,
                x_column
            )

            if fig is not None:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        elif numeric_columns:

            y_column = st.selectbox(
                "Select Y-axis",
                numeric_columns
            )

            fig = create_chart(
                df,
                chart_type,
                x_column,
                y_column
            )

            if fig is not None:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        else:
            st.warning(
                "No numerical columns available for this chart."
            )

    except Exception as e:
        st.error(f"Error loading dataset: {e}")

else:
    st.info("Please upload an Excel or CSV file to begin.")

# AI and Analysis Features

if df is not None:

    st.divider()
    st.header("🤖 AI-Powered Data Insights")

    st.write(
        "Let Llama 3.2 analyze your dataset "
        "and generate intelligent insights."
    )

    if st.button("✨ Generate AI Insights"):

        with st.spinner("AI is analyzing your dataset..."):
            insights = generate_ai_insights(df)

        st.subheader("AI Analysis Results")
        st.write(insights)

    # Automatic Chart Recommendations

    st.divider()
    st.header("📊 Automatic Chart Recommendations")

    recommendations = recommend_charts(df)

    if recommendations:

        for item in recommendations:

            with st.container(border=True):
                st.subheader(item["Chart"])
                st.write("Column:", item["Column"])
                st.info(item["Reason"])

    else:
        st.warning("No suitable charts found.")

    # Ask Your Data

    st.divider()
    st.header("💬 Ask Your Data")

    st.write("Ask any question about your uploaded dataset.")

    user_question = st.text_input(
        "Enter your question:",
        placeholder="Example: What is the average income?"
    )

    if st.button("Ask AI"):

        if user_question.strip():

            with st.spinner("AI is analyzing your question..."):
                answer = ask_your_data(df, user_question)

            st.subheader("🤖 AI Answer")
            st.write(answer)

        else:
            st.warning("Please enter a question.")

    # Download Analysis Report

    st.divider()
    st.header("📥 Download Analysis Report")

    report_text = f"""
DATA PILOT AI - ANALYSIS REPORT

Total Rows: {len(df)}
Total Columns: {len(df.columns)}

Column Names:
{', '.join(df.columns.astype(str))}

Missing Values:
{df.isnull().sum().to_string()}

Duplicate Rows:
{df.duplicated().sum()}

Dataset Summary:
{df.describe(include='all').to_string()}
"""

    st.download_button(
        label="📥 Download Report",
        data=report_text,
        file_name="DataPilot_Analysis_Report.txt",
        mime="text/plain"
    )

st.divider()

st.header("🧹 Automatic Data Cleaning")

st.write("Detect and clean missing values and duplicate records.")

if df is not None:

    if st.button("🧹 Clean Dataset"):

        cleaned_df, cleaning_report = clean_dataset(df)

        st.success("Dataset cleaned successfully!")

        st.subheader("Cleaning Report")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Duplicates Removed",
            cleaning_report["duplicates_removed"]
        )

        col2.metric(
            "Missing Values Filled",
            cleaning_report["missing_values_filled"]
        )

        col3.metric(
            "Remaining Missing Values",
            cleaning_report["remaining_missing_values"]
        )

        st.subheader("Cleaned Dataset Preview")

        st.dataframe(cleaned_df.head(10))

        st.download_button(
            label="📥 Download Cleaned Dataset",
            data=cleaned_df.to_csv(index=False),
            file_name="DataPilot_Cleaned_Dataset.csv",
            mime="text/csv"
        )