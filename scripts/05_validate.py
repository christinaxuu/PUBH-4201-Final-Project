
from pathlib import Path

import pandas as pd

RESULTS_DIR = Path("results")


def validate_data():
    """Validate the accuracy and consistency of project data."""

    merged = pd.read_csv(RESULTS_DIR / "merged_data.csv")
    demographics = pd.read_csv(
        RESULTS_DIR / "clean_demographics.csv"
    )

    # Check for duplicate states
    assert merged["state"].is_unique
    print("PASS: No duplicate states")

    # Check expected number of locations
    assert len(merged) == 50
    print("PASS: 50 matching geographic records")

    # Check valid percentage ranges
    assert merged["diabetes_prevalence"].between(0, 100).all()
    assert merged["food_insecurity"].between(0, 100).all()
    print("PASS: Valid prevalence percentages")

    # Check for missing values
    assert merged["diabetes_prevalence"].notna().all()
    assert merged["food_insecurity"].notna().all()
    print("PASS: No missing primary estimates")

    # Check Tennessee exclusion
    assert "TN" not in merged["state"].values
    print("PASS: Tennessee correctly excluded")

    # Compare selected values with source tables
    expected = {
        "AK": (8.9, 13.0),
        "AL": (13.2, 12.1),
        "AR": (13.8, 19.4),
        "CA": (11.5, 12.5)
    }

    for state, values in expected.items():
        row = merged.loc[merged["state"] == state].iloc[0]

        assert abs(row["diabetes_prevalence"] - values[0]) < 0.001
        assert abs(row["food_insecurity"] - values[1]) < 0.001

    print("PASS: Selected records match original source data")

    # Check demographic estimates
    assert demographics["diabetes_prevalence"].notna().all()
    assert demographics["diabetes_prevalence"].between(0, 100).all()
    print("PASS: Valid demographic estimates")

    print("\nAll validation checks passed!")


if __name__ == "__main__":
    validate_data()
