
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import pearsonr

RESULTS_DIR = Path("results")
FIGURES_DIR = Path("figures")

FIGURES_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def create_visualizations():
    """Generate figures for the final project."""

    df = pd.read_csv(RESULTS_DIR / "merged_data.csv")

    r, p = pearsonr(
        df["food_insecurity"],
        df["diabetes_prevalence"]
    )

    # Figure 1: Correlation scatterplot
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

    plt.xlabel("Household Food Insecurity, 2022–2024 (%)")
    plt.ylabel("Age-Adjusted Diabetes, 2024 (%)")

    plt.text(
        0.05, 0.95,
        f"Pearson r = {r:.3f}\np = {p:.3g}\nn = {len(df)}",
        transform=plt.gca().transAxes,
        verticalalignment="top"
    )

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "correlation_scatterplot.png",
        dpi=300
    )

    plt.close()

    # Figure 2: Highest diabetes prevalence
    top_diabetes = df.nlargest(
        10, "diabetes_prevalence"
    )

    plt.figure(figsize=(10, 7))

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

    # Figure 3: Highest food insecurity prevalence
    top_food = df.nlargest(10, "food_insecurity")

    plt.figure(figsize=(10, 7))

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
