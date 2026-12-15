
# AI Usage Documentation

## AI Tool Used

OpenAI ChatGPT (GPT-6.2)

## Purpose of AI Use

We used ChatGPT as a supporting tool throughout our project. Its main purpose was to assist with data cleaning, identify errors in our code, and help us troubleshoot programming issues.

We also used AI to help draft and revise Python code, organize our workflow, and improve code documentation. We collected the datasets, implemented the code, ran the scripts, and reviewed the results.

## Examples of Prompts

Examples of the questions and requests we gave AI include:

- How can we clean and prepare the CDC and USDA datasets?
- How can we reduce the size of the CDC dataset?
- How can we merge the datasets using state abbreviations?
- What is causing the errors in our Python scripts?
- How can we check for missing values and duplicate records?
- Where should we include comments to explain our code?

These are paraphrased examples of our requests during the project.

## Errors and Corrections

During the data cleaning process, we encountered several issues that AI helped us troubleshoot.

- The original CDC dataset was too large to upload directly to GitHub. We filtered it to retain the records relevant to our research question.
- The USDA dataset was not displaying the correct column headers. We corrected the number of rows skipped when importing the file.
- We encountered character encoding issues in the USDA dataset and adjusted the encoding settings.
- Missing demographic estimates were identified and excluded rather than replaced with zero.

We reran the scripts after making corrections to check that the issues were resolved.

## Human Review and Validation

We reviewed the outputs throughout the project to make sure the data was being processed correctly. We checked for missing values, duplicate states, invalid percentages, and inconsistencies between the merged data and selected source records.

We also reviewed the correlation results and visualizations to make sure they were consistent with the data.

The complete pipeline was successfully tested in GitHub Codespaces.

## Student Responsibilities

Our team was responsible for selecting the research question, collecting the datasets, implementing and testing the analysis, reviewing the findings, and preparing the final project deliverables.

AI-assisted code was used in the cleaning and validation.

We were responsible for deciding which suggestions to use and ensuring that our conclusions were supported by the data.

## Reflection

AI was helpful when we encountered unfamiliar programming issues or errors in our datasets. However, its suggestions were not always correct and sometimes required adjustments.

This project helped us better understand data cleaning, Python programming, statistical analysis, and the importance of checking computational results rather than relying entirely on AI-generated suggestions.
