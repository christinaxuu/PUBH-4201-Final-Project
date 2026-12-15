
"""
Checks the cleaned and merged datasets for errors
before the statistical results are interpreted.
"""

from pathlib import Path

import pandas as pd

RESULTS_DIR = Path("results")


def validate_data():
    """Validate the accuracy and consistency of project data."""

    merged = pd.read_csv(RESULTS_DIR / "merged_data.csv")

    demographics = pd.read_csv(
        RESULTS_DIR / "clean_demographics.csv"
    )

    # Duplicate locations could incorrectly give certain
    # states more weight in the correlation analysis.
    assert merged["state"].is_unique
    print("PASS: No duplicate states")

    # The expected dataset contains 49 states and Washington, D.C.
    assert len(merged) == 50
    print("PASS: 50 matching geographic records")

    # Prevalence estimates must fall within 0% and 100%.
    # Values outside this range indicate invalid data.
    assert merged["diabetes_prevalence"].between(0, 100).all()
    assert merged["food_insecurity"].between(0, 100).all()
    print("PASS: Valid prevalence percentages")

    # Both variables must contain available estimates
    # for each observation in the primary analysis.
    assert merged["diabetes_prevalence"].notna().all()
    assert merged["food_insecurity"].notna().all()
    print("PASS: No missing primary estimates")

    # Tennessee lacks a matching diabetes estimate
    # in the project's 2024 CDC input dataset.
    assert "TN" not in merged["state"].values
    print("PASS: Tennessee correctly excluded")

    # Selected values from the original source tables
    # are used to check the accuracy of the merged output.
    expected = {
        "AK": (8.9, 13.0),
        "AL": (13.2, 12.1),
        "AR": (13.8, 19.4),
        "CA": (11.5, 12.5)
    }

    for state, values in expected.items():
        row = merged.loc[merged["state"] == state].iloc[0]

        # Allow a small tolerance for floating-point precision.
        assert abs(row["diabetes_prevalence"] - values[0]) < 0.001
        assert abs(row["food_insecurity"] - values[1]) < 0.001

    print("PASS: Selected records match original source data")

    # Check the demographic dataset separately because it
    # is not included in the primary correlation analysis.
    assert demographics["diabetes_prevalence"].notna().all()
    assert demographics["diabetes_prevalence"].between(0, 100).all()
    print("PASS: Valid demographic estimates")

    # This message is displayed only if every assertion passes.
    print("\nAll validation checks passed!")


if __name__ == "__main__":
    validate_data()
