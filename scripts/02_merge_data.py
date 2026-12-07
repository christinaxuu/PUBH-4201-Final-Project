
from pathlib import Path

import pandas as pd

RESULTS_DIR = Path("results")


def merge_data():
    """Merge diabetes and food insecurity data by state."""

    diabetes = pd.read_csv(
        RESULTS_DIR / "clean_diabetes.csv"
    )

    food = pd.read_csv(
        RESULTS_DIR / "clean_food.csv"
    )

    # Identify unmatched locations
    diabetes_only = sorted(
        set(diabetes["state"]) - set(food["state"])
    )

    food_only = sorted(
        set(food["state"]) - set(diabetes["state"])
    )

    print("Locations only in diabetes data:", diabetes_only)
    print("Locations only in food data:", food_only)

    # Merge matching state records
    merged = pd.merge(
        diabetes,
        food,
        on="state",
        how="inner",
        validate="one_to_one"
    )

    merged = merged.sort_values("state")

    # Validate merged data
    assert merged["state"].is_unique

    assert merged["diabetes_prevalence"].between(0, 100).all()

    assert merged["food_insecurity"].between(0, 100).all()

    # Save the merged dataset
    merged.to_csv(
        RESULTS_DIR / "merged_data.csv",
        index=False
    )

    print(f"\nDiabetes records: {len(diabetes)}")
    print(f"Food insecurity records: {len(food)}")
    print(f"Successfully merged records: {len(merged)}")

    print("\nFirst five merged records:")

    print(merged[[
        "state",
        "diabetes_prevalence",
        "food_insecurity"
    ]].head().to_string(index=False))

    print("\nData merging completed successfully!")


if __name__ == "__main__":
    merge_data()
