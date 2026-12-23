import plotly.express as px
import pandas as pd


def create_chart(df, chart_type, x_column, y_column=None):

    # Work on a copy
    data = df.copy()

    # Remove missing values from selected columns
    if y_column:
        data = data.dropna(subset=[x_column, y_column])
    else:
        data = data.dropna(subset=[x_column])

    # Limit long text categories
    if data[x_column].dtype == "object":
        data[x_column] = data[x_column].astype(str).str.slice(0, 40)

    if chart_type == "Bar Chart":

        if y_column and pd.api.types.is_numeric_dtype(data[y_column]):
            fig = px.bar(
                data,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}",
                color=x_column
            )
        else:
            counts = data[x_column].value_counts().reset_index()
            counts.columns = [x_column, "Count"]

            fig = px.bar(
                counts,
                x=x_column,
                y="Count",
                title=f"Distribution of {x_column}"
            )

    elif chart_type == "Line Chart":

        fig = px.line(
            data,
            x=x_column,
            y=y_column,
            title=f"{y_column} Trend"
        )

    elif chart_type == "Scatter Plot":

        fig = px.scatter(
            data,
            x=x_column,
            y=y_column,
            title=f"{x_column} vs {y_column}"
        )

    elif chart_type == "Histogram":

        fig = px.histogram(
            data,
            x=x_column,
            title=f"Distribution of {x_column}"
        )

    else:
        return None

    fig.update_layout(
        template="plotly_dark",
        height=450,
        title_x=0.5,
        margin=dict(l=40, r=40, t=70, b=60)
    )

    return fig
def recommend_charts(df):

    recommendations = []

    # Important categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    # Important numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Remove ID columns
    numeric_columns = [
        col for col in numeric_columns
        if "id" not in col.lower()
    ]

    # Remove columns with too many or too few categories
    categorical_columns = [
        col for col in categorical_columns
        if 2 <= df[col].nunique() <= 15
    ]

    # Prioritize useful categorical columns
    priority_categorical = [
        "loan_status",
        "grade",
        "purpose",
        "home_ownership",
        "term"
    ]

    categorical_columns.sort(
        key=lambda col: (
            priority_categorical.index(col.lower())
            if col.lower() in priority_categorical
            else 100
        )
    )

    # Recommend maximum 5 Bar Charts
    for col in categorical_columns[:5]:

        recommendations.append({
            "Chart": "Bar Chart",
            "Column": col,
            "Reason": "Compare category frequencies."
        })

    # Prioritize useful numerical columns
    priority_numeric = [
        "loan_amnt",
        "int_rate",
        "annual_inc",
        "dti",
        "installment",
        "funded_amnt"
    ]

    numeric_columns.sort(
        key=lambda col: (
            priority_numeric.index(col.lower())
            if col.lower() in priority_numeric
            else 100
        )
    )

    # Recommend maximum 5 Histograms
    for col in numeric_columns[:5]:

        recommendations.append({
            "Chart": "Histogram",
            "Column": col,
            "Reason": "Understand numerical data distribution."
        })

    return recommendations

    # Automatic Charts Recommendations

    st.header("🤖 Automatic Chart Recommendations")

    recommendations = recommend_charts(df)

    if recommendations:

        for item in recommendations:

            with st.container(border=True):

                st.subheader(item["Chart"])

                st.write("Column:", item["Column"])

                st.info(item["Reason"])

    else:
        st.warning("No suitable charts found.") 