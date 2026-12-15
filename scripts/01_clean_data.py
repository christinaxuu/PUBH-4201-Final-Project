
"""
Prepares the CDC diabetes and USDA food insecurity
datasets for the state-level analysis.
"""

from pathlib import Path

import pandas as pd

# Define the input and output directories.
DATA_DIR = Path("data")
RESULTS_DIR = Path("results")

# Create the results folder if it does not already exist.
RESULTS_DIR.mkdir(exist_ok=True)


def clean_diabetes():
    """Clean state-level age-adjusted diabetes data."""

    df = pd.read_csv(DATA_DIR / "diabetes_age_adjusted.csv")

    # Standardize column names to make them easier to reference.
    df.columns = df.columns.str.strip().str.lower()

    # Keep only overall diagnosed diabetes estimates from 2024.
    df = df[
        (df["year"] == 2024)
        & (df["topic"] == "Diabetes")
        & (df["response"] == "Yes")
        & (df["break_out"] == "Overall")
    ].copy()

    # Retain the variables needed for the analysis and validation.
    df = df[[
        "locationabbr",
        "locationdesc",
        "data_value",
        "sample_size",
        "confidence_limit_low",
        "confidence_limit_high"
    ]]

    # Rename columns for consistency across the datasets.
    df = df.rename(columns={
        "locationabbr": "state",
        "locationdesc": "state_name",
        "data_value": "diabetes_prevalence",
        "confidence_limit_low": "lower_ci",
        "confidence_limit_high": "upper_ci"
    })

    # Convert prevalence values to numeric data.
    # Invalid or unavailable estimates become missing values.
    df["diabetes_prevalence"] = pd.to_numeric(
        df["diabetes_prevalence"], errors="coerce"
    )

    # Missing estimates are excluded rather than treated as zero.
    df = df.dropna(subset=["diabetes_prevalence"])

    # Export the cleaned dataset for the merging script.
    df.to_csv(
        RESULTS_DIR / "clean_diabetes.csv", index=False
    )

    print(f"Clean diabetes records: {len(df)}")


def clean_demographics():
    """Clean diabetes prevalence estimates by demographic group."""

    df = pd.read_csv(
        DATA_DIR / "diabetes_demographics.csv",
        low_memory=False
    )

    df.columns = df.columns.str.strip().str.lower()

    # Keep diagnosed diabetes records from the selected year.
    df = df[
        (df["year"] == 2024)
        & (df["topic"] == "Diabetes")
        & (df["response"] == "Yes")
    ].copy()

    # Retain the geographic and demographic variables.
    df = df[[
        "locationabbr",
        "break_out",
        "break_out_category",
        "data_value"
    ]]

    df = df.rename(columns={
        "locationabbr": "state",
        "break_out": "demographic_group",
        "break_out_category": "category",
        "data_value": "diabetes_prevalence"
    })

    # Convert prevalence estimates into numeric values.
    df["diabetes_prevalence"] = pd.to_numeric(
        df["diabetes_prevalence"], errors="coerce"
    )

    # Count missing estimates before removing them.
    missing = df["diabetes_prevalence"].isna().sum()

    print(f"Missing demographic estimates: {missing}")

    # Missing estimates do not indicate zero diabetes prevalence.
    df = df.dropna(subset=["diabetes_prevalence"])

    # Save demographic data separately from the primary analysis.
    df.to_csv(
        RESULTS_DIR / "clean_demographics.csv", index=False
    )

    print(f"Clean demographic records: {len(df)}")


def clean_food():
    """Clean USDA household food insecurity data."""

    # Skip the title row so pandas reads the correct column headers.
    # Use cp1252 to accommodate the original CSV file's encoding.
    df = pd.read_csv(
        DATA_DIR / "food_insecurity.csv",
        skiprows=1,
        encoding="cp1252"
    )

    df.columns = df.columns.str.strip()

    # Select the food insecurity variables relevant to the project.
    df = df[[
        "State",
        "Food insecurity prevalence (percent)",
        "Very low food security prevalence (percent)"
    ]]

    # Use consistent column names for merging and analysis.
    df = df.rename(columns={
        "State": "state",
        "Food insecurity prevalence (percent)":
            "food_insecurity",
        "Very low food security prevalence (percent)":
            "very_low_food_security"
    })

    # Remove extra spaces from geographic identifiers.
    df["state"] = df["state"].str.strip()

    # Keep valid two-letter geographic codes and remove
    # national totals, footnotes, and other unnecessary rows.
    df = df[
        df["state"].str.fullmatch(r"[A-Z]{2}", na=False)
    ].copy()

    # Convert both food insecurity measures to numeric values.
    df["food_insecurity"] = pd.to_numeric(
        df["food_insecurity"], errors="coerce"
    )

    df["very_low_food_security"] = pd.to_numeric(
        df["very_low_food_security"], errors="coerce"
    )

    # Exclude locations without a primary food insecurity estimate.
    df = df.dropna(subset=["food_insecurity"])

    # Export the cleaned USDA dataset.
    df.to_csv(
        RESULTS_DIR / "clean_food.csv", index=False
    )

    print(f"Clean food insecurity records: {len(df)}")


# Run all three cleaning functions when the script is executed directly.
if __name__ == "__main__":
    clean_diabetes()
    clean_demographics()
    clean_food()

    print("\nData cleaning completed successfully!")
