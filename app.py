import streamlit as st
import pandas as pd
import plotly.express as px

# PLOTLY CHART THEME
px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#174D3A",
    "#A3BFA8",
    "#36765A",
    "#34483C"
]

# PAGE CONFIGURATION
st.set_page_config(
    page_title="DataLens | Data Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)
# CUSTOM STYLING
st.markdown("""
<style>
    .stApp {
        background-color: #F7F6F0;
        color: #34483C;
    }

[data-testid="stSidebar"] {
    background-color: #174D3A;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background-color: #A3BFA8;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #F7F6F0;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #F7F6F0;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
    background-color: #174D3A;
    color: #FFFFFF;
}

    [data-testid="stSidebar"] * {
        color: #F7F6F0;
    }
h1, h2, h3 {
    color: #174D3A;
    font-weight: 700;
    letter-spacing: -0.4px;
}
    /* Dashboard header styling */
div[data-testid="stMarkdownContainer"] h1 {
    color: #F7F6F0;
}

div[data-testid="stMarkdownContainer"] h3 {
    color: #A3BFA8;
}

.stMetric {
    background-color: #FFFFFF;
    border: 1px solid #A3BFA8;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(23, 77, 58, 0.08);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stMetric:hover {
    transform: translateY(-4px);
    box-shadow: 0 7px 18px rgba(23, 77, 58, 0.15);
}

    .stMetric label {
        color: #34483C;
    }

    .stMetric [data-testid="stMetricValue"] {
        color: #174D3A;
    }

.stButton button {
    background-color: #174D3A;
    color: #FFFFFF;
    border: 1px solid #174D3A;
    border-radius: 10px;
    padding: 8px 20px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background-color: #36765A;
    color: #FFFFFF;
    border-color: #A3BFA8;
}

/* Download button styling */
[data-testid="stDownloadButton"] button {
    background-color: #174D3A !important;
    color: #FFFFFF !important;
    border: 1px solid #174D3A !important;
    border-radius: 10px !important;
    padding: 8px 20px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease;
}

[data-testid="stDownloadButton"] button:hover {
    background-color: #36765A !important;
    color: #FFFFFF !important;
    border-color: #A3BFA8 !important;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #A3BFA8;
    border-radius: 12px;
    padding: 5px;
    background-color: #FFFFFF;
    box-shadow: 0 3px 12px rgba(23, 77, 58, 0.06);
}
    hr {
        border-color: #A3BFA8;
    }
    [data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #F7F6F0;
    color: #174D3A;
    border: 1px solid #A3BFA8;
    border-radius: 10px;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #174D3A;
}
/* Dropdown styling */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1px solid #A3BFA8;
    border-radius: 8px;
}

.stMultiSelect div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1px solid #A3BFA8;
    border-radius: 8px;
}
/* Selected filter values */
.stMultiSelect span[data-baseweb="tag"] {
    background-color: #174D3A !important;
    color: #FFFFFF !important;
}

.stMultiSelect span[data-baseweb="tag"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

/* Focused dropdown and multiselect borders */
.stSelectbox div[data-baseweb="select"]:focus-within,
.stMultiSelect div[data-baseweb="select"]:focus-within {
    border-color: #174D3A !important;
    box-shadow: 0 0 0 1px #174D3A !important;
}
</style>
""", unsafe_allow_html=True)
# HEADER
st.markdown("""
<div style="
    background: linear-gradient(120deg, #123D2E, #174D3A, #36765A);
    padding: 25px 35px;
    border-radius: 18px;
    border-left: 6px solid #A3BFA8;
">
    <p style="
        color: #A3BFA8;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 3px;
        margin: 0;
    ">
        DATA ANALYTICS PLATFORM
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 style='color:#174D3A; margin-top:10px;'>📊 DataLens</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='color:#A3BFA8;'>Turn Data Into Meaningful Insights</h3>",
    unsafe_allow_html=True
)

st.write(
    "Your interactive data exploration workspace. Upload datasets, "
    "uncover hidden patterns, visualize trends, and transform raw "
    "information into meaningful insights."
)

# SIDEBAR
st.sidebar.title("DataLens")
st.sidebar.write("Your personal data exploration workspace.")

uploaded_file = st.sidebar.file_uploader(
    "Upload a CSV dataset",
    type=["csv"]
)

# SAMPLE DATA
def load_sample_data():
    return pd.DataFrame({
        "Department": [
            "Sales", "IT", "HR", "Finance", "Marketing",
            "Sales", "IT", "HR", "Finance", "Marketing"
        ],
        "Employee": [
            "Alice", "Brian", "Carol", "David", "Eva",
            "Frank", "Grace", "Henry", "Ivy", "James"
        ],
        "Salary": [
            45000, 65000, 42000, 58000, 50000,
            48000, 70000, 44000, 60000, 52000
        ],
        "Age": [25, 32, 28, 35, 30, 27, 34, 29, 38, 31],
        "Experience": [2, 7, 4, 10, 5, 3, 9, 4, 12, 6]
    })


# LOAD DATA
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success("Dataset uploaded successfully!")
    except Exception as e:
        st.error(f"Could not read the uploaded file: {e}")
        st.stop()
else:
    df = load_sample_data()
    st.sidebar.info("Showing sample employee dataset.")

# DATA OVERVIEW
st.header("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", f"{len(df):,}")

with col2:
    st.metric("Total Columns", len(df.columns))

with col3:
    st.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

with col4:
    st.metric(
        "Duplicate Rows",
        f"{df.duplicated().sum():,}"
    )

# DATA PREVIEW
st.divider()
st.header("Dataset Preview")

st.dataframe(df, use_container_width=True)

# DATA INSIGHTS
st.divider()
st.header("Statistical Insights")

numeric_columns = df.select_dtypes(include="number").columns.tolist()

if numeric_columns:
    st.write("Summary statistics for numerical columns:")
    st.dataframe(
        df[numeric_columns].describe(),
        use_container_width=True
    )
else:
    st.info("No numerical columns found in this dataset.")

# VISUALIZATION
st.divider()
st.header("Interactive Data Visualization")

if len(df.columns) > 0:
    chart_type = st.selectbox(
        "Choose chart type",
        ["Bar Chart", "Line Chart", "Scatter Plot", "Histogram"]
    )

    available_columns = df.columns.tolist()

    x_column = st.selectbox(
        "Select X-axis / Category",
        available_columns
    )

    y_column = None

    if chart_type != "Histogram" and numeric_columns:
        y_column = st.selectbox(
            "Select numerical Y-axis",
            numeric_columns
        )

    if chart_type == "Bar Chart" and y_column:
        chart_data = df.groupby(x_column, dropna=False)[
            y_column
        ].mean().reset_index()

        fig = px.bar(
            chart_data,
            x=x_column,
            y=y_column,
            title=f"Average {y_column} by {x_column}",
            color_discrete_sequence=["#A3BFA8"]
        )
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line Chart" and y_column:
        fig = px.line(
            df.sort_values(x_column),
            x=x_column,
            y=y_column,
            markers=True,
            title=f"{y_column} across {x_column}"
        )

        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Scatter Plot" and y_column:
        fig = px.scatter(
            df,
            x=x_column,
            y=y_column,
            title=f"{y_column} vs {x_column}"
        )

        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Histogram":
        if x_column in numeric_columns:
            fig = px.histogram(
                df,
                x=x_column,
                title=f"Distribution of {x_column}"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Please select a numerical column for the histogram.")

    elif chart_type != "Histogram":
        st.warning("This chart requires at least one numerical column.")

# FILTER DATA
st.divider()
st.header("Filter Dataset")

filter_column = st.selectbox(
    "Choose a column to filter",
    df.columns.tolist(),
    key="filter_column"
)

filter_values = df[filter_column].dropna().unique().tolist()

selected_values = st.multiselect(
    "Select values",
    filter_values,
    default=filter_values,
    key="selected_values"
)

filtered_df = df[df[filter_column].isin(selected_values)]

st.write(f"Showing {len(filtered_df):,} of {len(df):,} records.")

st.dataframe(filtered_df, use_container_width=True)

# DOWNLOAD
st.divider()
st.header("Download Processed Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv_data,
    file_name="datalens_processed_data.csv",
    mime="text/csv"
)

# FOOTER
st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 22px 10px;
    margin-top: 30px;
    border-top: 1px solid #A3BFA8;
    color: #34483C;
    font-size: 13px;
">
    <strong style="color: #174D3A;">DataLens</strong>
    <span> | Built with Python, Streamlit, Pandas & Plotly</span>
    <br>
    <span style="color: #789080;">Turning data into meaningful insights.</span>
</div>
""", unsafe_allow_html=True)