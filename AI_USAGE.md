
# AI Usage Documentation

## AI Tool Used

- Tool: OpenAI ChatGPT
- Model: GPT-6.2
- Purpose: Programming assistance, troubleshooting, data analysis, and documentation.

## How We Used AI

Throughout this project, we used ChatGPT to assist with developing our Python workflow. AI was particularly helpful when writing scripts, troubleshooting errors, and working with datasets that had different formats.

We also used AI to help organize our GitHub repository, understand statistical methods, develop visualizations, and create a reproducible workflow.

The code and suggestions provided by AI were tested throughout the project rather than accepted without review.

## Key Prompts

Some of the actual prompts used during the project included:

- "Can u tell me wht steps i have to do next and wht steps Niyaa alr completed"
- "No one has done any programming on the GitHub so I think I need to do that"
- "Do they all need to b CSV"
- "One of the file its saying it too big to add"
- "Do I need comments in all of the code?"
- "Make it not sound like AI like professional like students wrote it"

We also provided screenshots of our Python scripts and terminal outputs throughout the process to troubleshoot errors and verify that each stage of the workflow was running successfully.

## AI-Generated Work

ChatGPT assisted with generating the initial code for the following scripts:

| Script | Purpose |
|---|---|
| 01_clean_data.py | Cleaning and preparing the datasets |
| 02_merge_data.py | Combining CDC and USDA data |
| 03_analysis.py | Calculating descriptive statistics and correlations |
| 04_visualizations.py | Generating graphs |
| 05_validate.py | Checking data accuracy and consistency |
| run_pipeline.sh | Automating the complete workflow |

AI also assisted with drafting the README, project documentation, and presentation materials.

## Student Contributions and Oversight

Our team was responsible for collecting the datasets, establishing the research question, preparing the files, implementing the scripts, reviewing the outputs, and interpreting the findings.

We ran the AI-generated code in GitHub Codespaces and tested each script before moving on to the next stage.

When errors occurred, we reviewed the terminal output, worked through the problem, made corrections, and reran the scripts.

We also maintained GitHub commits throughout the development process to document our progress.

## Challenges and Corrections

### Large CDC Dataset

One of the first challenges we encountered was that the original age-adjusted diabetes CSV was too large to upload directly through GitHub.

The original dataset contained approximately 91,981 records and was about 28 MB.

With AI assistance, we filtered the dataset to retain relevant 2024 diagnosed diabetes records. This reduced the dataset to 53 records and approximately 15 KB while preserving the original columns.

This filtering was performed before uploading the file to GitHub. The automated pipeline uses the filtered dataset.

### Incorrect CSV Headers

When we initially imported the USDA food insecurity dataset, the AI-generated code used the following setting:

skiprows=2

After reviewing the output, we noticed that the program was treating the first data record as the column headers.

We corrected the setting to:

skiprows=1

We then reran the script and confirmed that the correct column names were displayed.

### Character Encoding

The USDA dataset also contained formatting and character encoding issues.

The cleaning script was updated to use cp1252 encoding to accommodate the formatting of the original CSV file.

### Missing Demographic Estimates

During data cleaning, we identified 310 missing demographic prevalence estimates.

Rather than replacing these estimates with zero, we excluded them from the cleaned demographic dataset. This left 1,176 usable demographic records.

Replacing unavailable estimates with zero could have introduced inaccurate information into the analysis.

## Scientific Validation

To check the accuracy of our data and AI-assisted code, we implemented a separate validation script.

The validation process included checking for:

- Duplicate geographic records.
- Missing values in the primary analysis.
- Prevalence percentages outside the range of 0 to 100.
- The expected number of matched geographic observations.
- The exclusion of Tennessee because it lacked a matching diabetes estimate.
- Agreement between selected records and the original CDC and USDA datasets.

For example, we checked the following values against the source tables:

| State | Diabetes Prevalence | Food Insecurity |
|---|---:|---:|
| Alaska | 8.9% | 13.0% |
| Alabama | 13.2% | 12.1% |
| Arkansas | 13.8% | 19.4% |
| California | 11.5% | 12.5% |

All implemented validation checks passed.

We also successfully ran the complete pipeline in GitHub Codespaces to confirm that the scripts worked together.

## Review of Statistical Findings

The final analysis included 50 geographic observations, representing 49 states and Washington, D.C.

Our statistical results were:

- Pearson correlation: 0.6803
- Spearman correlation: 0.6412
- Both p-values were below 0.001.

We reviewed the statistical outputs and visualizations before including them in our final presentation.

Although the results showed a positive association, we recognized that the analysis could not establish causation or determine individual-level risk.

## Limitations of AI Assistance

While ChatGPT helped us complete several technical aspects of the project, some of its initial suggestions required corrections.

AI-generated code may contain incorrect assumptions about dataset formatting, column names, or statistical methods. This is why testing and reviewing the output was an important part of our workflow.

Our validation checks helped identify potential problems, although they do not guarantee that every possible error was detected.

The workflow was tested in our existing GitHub Codespaces environment, but installation in a completely separate environment has not been independently verified.

## Reflection

Using generative AI helped us work through programming challenges and better understand how to organize a computational research project.

One of the most important lessons from this project was that AI can be useful for generating code, but its outputs still require human review and verification.

By running the scripts, inspecting the results, correcting errors, and comparing selected values with the original datasets, we were able to use AI as a supporting tool while maintaining responsibility for our work.
