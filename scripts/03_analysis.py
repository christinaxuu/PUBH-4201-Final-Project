
"""
Calculates descriptive statistics and correlations
between food insecurity and diabetes prevalence.
"""

from pathlib import Path

import pandas as pd
from scipy.stats import pearsonr, spearmanr

RESULTS_DIR = Path("results")


def analyze_data():
    """Analyze the association between food insecurity and diabetes."""

    # Load the matched geographic observations.
    df = pd.read_csv(RESULTS_DIR / "merged_data.csv")

    # Select the two primary variables for analysis.
    columns = ["diabetes_prevalence", "food_insecurity"]

    # Summarize the distribution of both prevalence measures.
    # Each geographic location receives equal weight.
    summary = df[columns].describe()

    summary.to_csv(
        RESULTS_DIR / "summary_statistics.csv"
    )

    print("\nDESCRIPTIVE STATISTICS")
    print(summary.round(2))

    # Pearson correlation measures the strength and direction
    # of the linear relationship between the two variables.
    r, p = pearsonr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    # Spearman correlation compares ranked values to determine
    # whether the positive association is consistent across methods.
    rho, spearman_p = spearmanr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    # Store coefficients, p-values, and sample sizes together
    # so the statistical results can be reviewed later.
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

    # Identify locations with the highest diabetes prevalence
    # to examine geographic patterns.
    print("\nTOP 5 DIABETES PREVALENCE")

    print(df.nlargest(5, "diabetes_prevalence")[
        ["state_name", "diabetes_prevalence"]
    ].to_string(index=False))

    # Identify locations with the highest food insecurity
    # for comparison with the diabetes rankings.
    print("\nTOP 5 FOOD INSECURITY")

    print(df.nlargest(5, "food_insecurity")[
        ["state_name", "food_insecurity"]
    ].to_string(index=False))

    # These correlations describe state-level associations.
    # They do not establish individual-level risk or causation.
    print("\nStatistical analysis completed successfully!")


if __name__ == "__main__":
    analyze_data()
