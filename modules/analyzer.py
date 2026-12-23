import pandas as pd


def analyze_dataset(df):

    # Select numerical columns
    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.empty:
        return None

    # Calculate statistical summary
    summary = pd.DataFrame({
        "Mean": numeric_df.mean(),
        "Median": numeric_df.median(),
        "Minimum": numeric_df.min(),
        "Maximum": numeric_df.max(),
        "Standard Deviation": numeric_df.std()
    })

    return summary.round(2)