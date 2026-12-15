
# Food Insecurity and Diabetes Prevalence Across the United States

PUBH 4201: Practical Computing in Health Data Science  
George Washington University | Fall 2026

Team Members: Marium Kalhoro, Niyya Ousso, and Christina Xu

## Project Overview

For our final project, we wanted to explore the relationship between food insecurity and diabetes prevalence across the United States. Food insecurity is an important public health issue because limited access to nutritious and affordable food can affect overall health and make managing chronic conditions more difficult.

We used publicly available data from the CDC and USDA to examine whether states with higher rates of household food insecurity also tend to have higher rates of diagnosed diabetes. We developed a Python workflow to clean, combine, analyze, and visualize the data while making sure our results could be reproduced.

## Research Question

Are higher rates of household food insecurity associated with higher age-adjusted diabetes prevalence across U.S. states?

Our hypothesis was that states with higher food insecurity rates would also tend to have higher diabetes prevalence.


## Data Sources

We used three publicly available datasets for this project.

### CDC Behavioral Risk Factor Surveillance System (BRFSS)

- 2024 age-adjusted diabetes prevalence among adults aged 18 and older.
- 2024 diabetes prevalence estimates across demographic groups.

[CDC Age-Adjusted Diabetes Data](https://data.cdc.gov/Behavioral-Risk-Factors/Behavioral-Risk-Factor-Surveillance-System-BRFSS-A/d2rk-yvas)

[CDC Demographic Diabetes Data](https://data.cdc.gov/Behavioral-Risk-Factors/Behavioral-Risk-Factor-Surveillance-System-BRFSS-P/dttw-5yxu)

### USDA Economic Research Service (ERS)

- Household food insecurity prevalence by state.
- Very low food security prevalence by state.
- Estimates averaged across 2022–2024.

[USDA Food Security Data](https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/key-statistics-graphics)

[USDA Household Food Security in the United States in 2024](https://ers.usda.gov/publications/113622)

### Project Datasets

The CSV files used in our analysis are available in the repository:

- [Age-Adjusted Diabetes CSV](data/diabetes_age_adjusted.csv)
- [Demographic Diabetes CSV](data/diabetes_demographics.csv)
- [Food Insecurity CSV](data/food_insecurity.csv)

## Repository Organization

| File or Folder | Description |
|---|---|
| data/ | CDC and USDA input datasets |
| scripts/ | Python scripts used throughout the analysis |
| results/ | Cleaned datasets and statistical results |
| figures/ | Graphs generated from the analysis |
| requirements.txt | Required Python packages |
| run_pipeline.sh | Runs the complete analysis |
| README.md | Project information and instructions |
| AI_USAGE.md | Documentation of AI assistance |

## Tools and Software

We completed our analysis using Python in GitHub Codespaces. The main libraries and tools used were:

- Pandas for data cleaning and merging
- SciPy for statistical analysis
- Matplotlib and Seaborn for visualization
- NumPy for numerical operations
- GitHub for version control
- Bash for automating the workflow

## How to Run the Project

First, clone the repository:

```bash
git clone https://github.com/christinaxuu/PUBH-4201-Final-Project.git
cd PUBH-4201-Final-Project
```

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

Run the complete workflow:

```bash
bash run_pipeline.sh
```

The pipeline runs all five Python scripts in the required order. Once completed, the cleaned datasets and statistical results can be found in the results folder, and the graphs can be found in the figures folder.

The input datasets are already included in the repository. A compatible Python environment and Bash are required.

## Methods

### Data Cleaning

Script: `scripts/01_clean_data.py`

Before beginning our analysis, we needed to prepare the three datasets so they could be used together.

One challenge we encountered was that the original age-adjusted CDC file was too large to upload directly to GitHub. The file contained 91,981 records and was approximately 28 MB. With AI assistance, we filtered it to include only relevant 2024 diagnosed diabetes records. This reduced the file to 53 records and approximately 15 KB while keeping the original columns.

This initial filtering was completed before the dataset was uploaded to GitHub. The automated workflow starts with the filtered file.

During the cleaning process, we standardized column names, converted prevalence values into numeric data, corrected CSV formatting, and removed unavailable estimates.

For the demographic dataset, 310 missing estimates were excluded, leaving 1,176 usable records. We did not replace missing values with zero because doing so could affect the accuracy of the results.

### Data Merging

Script: `scripts/02_merge_data.py`

We used state abbreviations as the common identifier between the CDC and USDA datasets. A one-to-one inner join allowed us to keep only geographic locations that appeared in both datasets.

The final dataset contained 50 observations, representing 49 states and Washington, D.C. Tennessee was excluded because there was no matching diabetes estimate in our input data. Territories without matching USDA records were also excluded.

### Data Validation

Script: `scripts/05_validate.py`

Before interpreting our results, we checked the cleaned and merged datasets for potential errors.

Our validation checks included:

- Duplicate state records
- Missing prevalence estimates
- Percentages outside the range of 0 to 100
- The expected number of matched locations
- The exclusion of Tennessee
- Agreement between selected values and the original CDC and USDA datasets

All implemented validation checks passed. We also successfully ran the complete pipeline in GitHub Codespaces.

### Statistical Analysis

Script: `scripts/03_analysis.py`

We calculated descriptive statistics to summarize diabetes prevalence and food insecurity across the matched locations.

We used Pearson correlation to measure the strength and direction of the linear relationship between the two variables. We also calculated Spearman correlation to determine whether the association was consistent when comparing ranked values.

Using both methods allowed us to examine the relationship from two different perspectives.

### Data Visualization

Script: `scripts/04_visualizations.py`

We created three graphs to help communicate our findings:

- A scatterplot showing the relationship between food insecurity and diabetes prevalence.
- A bar graph showing the ten locations with the highest diabetes prevalence.
- A bar graph showing the ten locations with the highest food insecurity prevalence.

## Results

### Data Preparation Summary

| Measure | Number of Records |
|---|---:|
| Original age-adjusted CDC dataset | 91,981 |
| Filtered age-adjusted CDC dataset | 53 |
| USDA food insecurity dataset | 51 |
| Final merged dataset | 50 |
| Usable demographic estimates | 1,176 |
| Missing demographic estimates excluded | 310 |

### Correlation Results

| Statistical Test | Correlation | P-value |
|---|---:|---:|
| Pearson | 0.6803 | 5.50e-08 |
| Spearman | 0.6412 | 5.27e-07 |

Both tests showed a moderately strong positive association between food insecurity and diabetes prevalence. Both p-values were below 0.001 under the standard assumptions of the tests.

These findings support our hypothesis that locations with higher household food insecurity tend to have higher age-adjusted diabetes prevalence.

![Correlation Scatterplot](figures/correlation_scatterplot.png)

### Geographic Patterns

West Virginia had the highest age-adjusted diabetes prevalence at 15.6%, while Arkansas had the highest household food insecurity prevalence at 19.4% among the matched locations.

Another interesting finding was that four states appeared in both top-five prevalence lists: Arkansas, Kentucky, Louisiana, and Mississippi.

This overlap was consistent with the positive association observed in our statistical analysis.

![Diabetes Prevalence](figures/top_diabetes.png)

![Food Insecurity Prevalence](figures/top_food_insecurity.png)

## Discussion and Limitations

Our results suggest that food insecurity and diabetes prevalence are related at the state level. However, there are several limitations to consider.

- The diabetes data was collected in 2024, while the food insecurity data represents an average from 2022–2024.
- Diabetes prevalence is based on self-reported diagnoses.
- The datasets measure different populations: adults with diabetes and households experiencing food insecurity.
- We did not control for other factors such as poverty, income, or access to healthcare.
- Tennessee and unmatched territories were not included in the analysis.
- The demographic dataset was cleaned and validated but was not included in the primary correlation analysis.
- Each geographic location was given equal weight, regardless of population size.
- Geographic locations may not be statistically independent.

Because our analysis was conducted at the state level, we cannot determine whether individuals with diabetes personally experienced food insecurity. Our results show an association, not a causal relationship.

Future research could include individual-level data, demographic comparisons, and additional social and economic factors.

## AI Assistance

## AI Assistance

We used ChatGPT to assist with data cleaning, identifying errors, troubleshooting, and developing Python code when needed. We reviewed and tested the code to ensure the results were accurate and consistent with our datasets.

For more information about our use of AI, see [AI_USAGE.md](AI_USAGE.md).

## Reproducibility and Version Control

We divided our analysis into five Python scripts rather than placing everything into one large script. Each script has a specific purpose, which made the code easier to organize, test, and troubleshoot.

We included a requirements.txt file to record the software dependencies and a Bash script to automate the complete analysis.

We used GitHub throughout the project to track changes and commit our work as different stages of the analysis were completed.

The pipeline was successfully tested in our existing GitHub Codespaces environment. Installation in a separate, clean environment has not yet been independently verified.

## Contributions


## Team Contributions

### Marium Kalhoro
- Assisted with data preparation, cleaning, and integration.
- Developed and tested the Python analysis workflow.
- Conducted statistical analysis and generated visualizations.
- Contributed to data validation, reproducibility, and the final presentation.

### Niyya Ousso
- Researched and identified relevant public health datasets.
- Collected, organized, and cleaned the source data.
- Contributed to the research methodology and interpretation of findings.
- Assisted with project documentation and presentation preparation.

### Christina Xu
- Assisted with project planning and research development.
- Contributed to reviewing and interpreting the analysis results.
- Assisted with communicating the findings and discussing study limitations.
- Contributed to the preparation and review of final project deliverables.


## Conclusion

Overall, our project found a positive association between household food insecurity and diabetes prevalence across 49 states and Washington, D.C.

Although our findings do not establish causation, they highlight the importance of considering food access and other social determinants when studying chronic disease outcomes.

This project also gave us practical experience with data cleaning, statistical analysis, reproducible computing, version control, and the responsible use of generative AI in public health research.
