
#!/usr/bin/env bash

# Stop the pipeline if any script fails.
set -e

# Run all scripts from the project directory.
cd "$(dirname "$0")"

# Create folders for the results and visualizations.
mkdir -p results figures

# Clean and prepare the CDC and USDA datasets.
echo "Step 1: Cleaning data"
python scripts/01_clean_data.py

# Merge the cleaned datasets using state abbreviations.
echo "Step 2: Merging datasets"
python scripts/02_merge_data.py

# Check the accuracy and consistency of the merged data.
echo "Step 3: Validating data"
python scripts/05_validate.py

# Calculate descriptive statistics and correlations.
echo "Step 4: Statistical analysis"
python scripts/03_analysis.py

# Generate graphs to communicate the findings.
echo "Step 5: Creating visualizations"
python scripts/04_visualizations.py

# Confirm that all scripts ran successfully.
echo "Pipeline completed successfully!"
