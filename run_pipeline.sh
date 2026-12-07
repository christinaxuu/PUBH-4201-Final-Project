
#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

mkdir -p results figures

echo "Step 1: Cleaning data"
python scripts/01_clean_data.py

echo "Step 2: Merging datasets"
python scripts/02_merge_data.py

echo "Step 3: Validating data"
python scripts/05_validate.py

echo "Step 4: Statistical analysis"
python scripts/03_analysis.py

echo "Step 5: Creating visualizations"
python scripts/04_visualizations.py

echo "Pipeline completed successfully!"
