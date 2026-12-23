import pandas as pd


def analyze_data_quality(df):

    # Total missing values
    missing_values = df.isnull().sum()

    # Total duplicate rows
    duplicate_rows = df.duplicated().sum()

    # Column information
    column_info = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": missing_values.values,
        "Missing Percentage": (
            missing_values.values / len(df) * 100
        ).round(2)
    })

    # Dataset summary
    report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(missing_values.sum()),
        "duplicate_rows": int(duplicate_rows)
    }

    return report, column_info

def clean_dataset(df):

    cleaned_df = df.copy()

    # Step 1: Remove duplicate rows
    duplicates_removed = cleaned_df.duplicated().sum()
    cleaned_df = cleaned_df.drop_duplicates()

    # Step 2: Handle missing values
    missing_filled = 0

    for column in cleaned_df.columns:

        missing_count = cleaned_df[column].isnull().sum()

        if missing_count > 0:

            if pd.api.types.is_numeric_dtype(cleaned_df[column]):

                median_value = cleaned_df[column].median()

                if pd.notna(median_value):
                    cleaned_df[column] = cleaned_df[column].fillna(median_value)
                    missing_filled += missing_count

            else:

                mode_value = cleaned_df[column].mode()

                if not mode_value.empty:
                    cleaned_df[column] = cleaned_df[column].fillna(mode_value[0])
                    missing_filled += missing_count

    # Step 3: Cleaning Report
    cleaning_report = {
        "duplicates_removed": int(duplicates_removed),
        "missing_values_filled": int(missing_filled),
        "remaining_missing_values": int(cleaned_df.isnull().sum().sum()),
        "remaining_rows": len(cleaned_df)
    }

    return cleaned_df, cleaning_report