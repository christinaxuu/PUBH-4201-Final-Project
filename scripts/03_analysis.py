
from pathlib import Path

import pandas as pd
from scipy.stats import pearsonr, spearmanr

RESULTS_DIR = Path("results")


def analyze_data():
    """Analyze the relationship between food insecurity and diabetes."""

    df = pd.read_csv(RESULTS_DIR / "merged_data.csv")

    # Descriptive statistics
    columns = ["diabetes_prevalence", "food_insecurity"]

    summary = df[columns].describe()

    summary.to_csv(
        RESULTS_DIR / "summary_statistics.csv"
    )

    print("\nDESCRIPTIVE STATISTICS")
    print(summary.round(2))

    # Pearson correlation
    r, p = pearsonr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    # Spearman correlation
    rho, spearman_p = spearmanr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    correlation = pd.DataFrame({
        "method": ["Pearson", "Spearman"],
        "coefficient": [r, rho],
        "p_value": [p, spearman_p],
        "sample_size": [len(df), len(df)]
    })

    correlation.to_csv(
        RESULTS_DIR / "correlation_results.csv",
        index=False
    )

    print("\nCORRELATION RESULTS")
    print(f"Number of locations: {len(df)}")
    print(f"Pearson correlation: {r:.4f}")
    print(f"Pearson p-value: {p:.6g}")
    print(f"Spearman correlation: {rho:.4f}")
    print(f"Spearman p-value: {spearman_p:.6g}")

    # Five locations with highest diabetes prevalence
    print("\nTOP 5 DIABETES PREVALENCE")

    print(df.nlargest(5, "diabetes_prevalence")[
        ["state_name", "diabetes_prevalence"]
    ].to_string(index=False))

    # Five locations with highest food insecurity
    print("\nTOP 5 FOOD INSECURITY")

    print(df.nlargest(5, "food_insecurity")[
        ["state_name", "food_insecurity"]
    ].to_string(index=False))

    print("\nStatistical analysis completed successfully!")


if __name__ == "__main__":
    analyze_data()
