
"""
Generates graphs to communicate the statistical findings
and geographic differences in prevalence.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import pearsonr

RESULTS_DIR = Path("results")
FIGURES_DIR = Path("figures")

# Create an output directory for the generated graphs.
FIGURES_DIR.mkdir(exist_ok=True)

# Apply a consistent visual style across all figures.
sns.set_theme(style="whitegrid")


def create_visualizations():
    """Generate the three main project visualizations."""

    df = pd.read_csv(RESULTS_DIR / "merged_data.csv")

    # Calculate the Pearson coefficient and p-value
    # for display alongside the scatterplot.
    r, p = pearsonr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    # Figure 1: Each point represents one geographic location.
    # The regression line illustrates the overall linear trend.
    plt.figure(figsize=(10, 7))

    sns.regplot(
        data=df,
        x="food_insecurity",
        y="diabetes_prevalence"
    )

    plt.title(
        "Relationship Between Food Insecurity "
        "and Diabetes Prevalence"
    )

    # Include the reporting periods because the datasets
    # do not cover exactly the same time frame.
    plt.xlabel("Household Food Insecurity, 2022–2024 (%)")
    plt.ylabel("Age-Adjusted Diabetes, 2024 (%)")

    # Display the correlation statistics directly on the graph.
    plt.text(
        0.05, 0.95,
        f"Pearson r = {r:.3f}\np = {p:.3g}\nn = {len(df)}",
        transform=plt.gca().transAxes,
        verticalalignment="top"
    )

    # Prevent labels from being cut off when saving the figure.
    plt.tight_layout()

    # Export at high resolution for the poster and presentation.
    plt.savefig(
        FIGURES_DIR / "correlation_scatterplot.png",
        dpi=300
    )

    plt.close()

    # Figure 2: Select the ten locations with the highest
    # age-adjusted diabetes prevalence.
    top_diabetes = df.nlargest(
        10, "diabetes_prevalence"
    )

    plt.figure(figsize=(10, 7))

    # Horizontal bars make longer state names easier to read.
    sns.barplot(
        data=top_diabetes,
        x="diabetes_prevalence",
        y="state_name"
    )

    plt.title("Top 10 Locations by Diabetes Prevalence")
    plt.xlabel("Age-Adjusted Diabetes Prevalence (%)")
    plt.ylabel("State or District")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "top_diabetes.png",
        dpi=300
    )

    plt.close()

    # Figure 3: Select the ten locations with the highest
    # household food insecurity prevalence.
    top_food = df.nlargest(10, "food_insecurity")

    plt.figure(figsize=(10, 7))

    # Use the same graph format to make geographic
    # comparisons easier across the two prevalence measures.
    sns.barplot(
        data=top_food,
        x="food_insecurity",
        y="state_name"
    )

    plt.title("Top 10 Locations by Food Insecurity")
    plt.xlabel("Household Food Insecurity (%)")
    plt.ylabel("State or District")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "top_food_insecurity.png",
        dpi=300
    )

    plt.close()

    print("All three visualizations created successfully!")


if __name__ == "__main__":
    create_visualizations()
