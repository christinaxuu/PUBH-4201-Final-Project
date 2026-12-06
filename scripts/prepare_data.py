from pathlib import Path

import pandas as pd

usda = pd.read_csv(
    "data/raw/usda_mapdata.csv",
    header=1, # this tells Python to skip the first line since it is the title of the data and go straight to the actual data.
    encoding_errors="replace", # this tells Python to replace any unreadable characters like asterisks or dashes in the title so the CSV can load.
)

# This removes extra spaces from any column names so that pandas can find them by name.
usda.columns = usda.columns.str.strip()

usda = usda[["State", "Food insecurity prevalence (percent)"]].rename(
    columns={
        "State": "state_abbr", # this renames the state to state_abbr so that it can be used when joining with the CDC table.
        "Food insecurity prevalence (percent)": "food_insecurity_pct", # this keeps the 2022-2024 household food insercity percentage.
    }
)


# This reads the CDC file with the age-adjusted estimates.
cdc = pd.read_csv("data/raw/cdc_diabetes_2024.csv")

cdc_overall = cdc.loc[
    (cdc["Year"] == 2024) # We are looking at 2024 data for this so the year is prevalent.
    & (cdc["QuestionID"] == "DIABETE4") # DIABETE4 brings forth the question about if patients have ever been told they have diabetes.
    & (cdc["Response"] == "Yes") # We want to see the responses that are YES to diabetes for the overall adult population. 
    & (cdc["Break_Out"] == "Overall"),
    ["Locationabbr", "Data_value"], # this is where we can find the age-adjusted prevalence of diagnosed diabetes among adults in that state
].rename(
    columns={
        "Locationabbr": "state_abbr",
        "Data_value": "diabetes_pct",
    }
)

# This checks how many CDC rows passed the filters before merging.
print(f"CDC overall rows: {len(cdc_overall)}")



# This standardizes state abbreviations before matching the two tables.
usda["state_abbr"] = usda["state_abbr"].str.strip().str.upper()
cdc_overall["state_abbr"] = cdc_overall["state_abbr"].str.strip().str.upper()


usda_states = usda.loc[
    usda["state_abbr"].str.fullmatch(r"[A-Z]{2}", na=False) #this helps remove the summary row and notes at the bottom of the file
    & (usda["state_abbr"] != "DC") # This tells Python to exclude DC from the analysis since it's not a state and keep abbreviations of the state codes.
].copy()

# This keeps all USDA states so we can see which ones have no match in the CDC file (which is TN).
# This makes sure that each state comes up at most once in each table.
merge_check = usda_states.merge(
    cdc_overall,
    on="state_abbr",
    how="left",
    validate="one_to_one",
    indicator=True,
)

# This makes sure that the analysis uses states with both percentages available.
state_analysis = merge_check.dropna(
    subset=["food_insecurity_pct", "diabetes_pct"]
).drop(columns="_merge")

print("USDA state rows:", len(usda_states))
print("States without a CDC match:",
      merge_check.loc[merge_check["_merge"] == "left_only", "state_abbr"].tolist())
print("States ready for analysis:", len(state_analysis))





output_dir = Path("data/processed") # this crates a folder to store the files made by the script
output_dir.mkdir(parents=True, exist_ok=True) #exist_ok=True lets us rerun even if the folder already exists.

# Save one row per state with both a USDA food insecurity estimate and a CDC
# Marium will use these 49 rows for the correlation and scatterplot.
state_analysis.to_csv(output_dir / "state_analysis.csv", index=False) #index=False leaves the extra row panda would write

# Save all 50 USDA state rows with their merge status so we can verify what matched.
# Tennessee is marked left_only because it is only in the USDA file and doesn't have any 2024 CDC data based on the CDC file.
merge_check.to_csv(output_dir / "state_merge_audit.csv", index=False)




#=========================================================================
# This reads the CDC file that contains diabetes estimates by demographic group.
demographics = pd.read_csv("data/raw/cdc_diabetes_demographic_2024.csv")
demographics["Locationabbr"] = demographics["Locationabbr"].str.strip().str.upper()

# Keep the same year, diabetes question, and Yes response as the overall table.
categories = ["Sex", "Education Attained", "Race/Ethnicity", "Age Group"] # This looks at the four demographic categories we want to observe and limit the rows to states.

cdc_subgroups = demographics.loc[
    (demographics["Year"] == 2024)
    & (demographics["QuestionID"] == "DIABETE4")
    & (demographics["Response"] == "Yes")
    & demographics["Break_Out_Category"].isin(categories)
    & demographics["Locationabbr"].isin(usda_states["state_abbr"]),
    ["Locationabbr", "Break_Out_Category", "Break_Out", "Data_value",
     "Data_Value_Footnote"],
].rename(columns={
    "Locationabbr": "state_abbr",
    "Break_Out_Category": "demographic_category",
    "Break_Out": "demographic_group",
    "Data_value": "diabetes_crude_pct",
    "Data_Value_Footnote": "cdc_footnote",
})
# Save the subgroup estimates for descriptive charts.
# Keeps missing estimates blank and retains the CDC footnote when available.
cdc_subgroups.to_csv(output_dir / "cdc_subgroups.csv", index=False)

print("Demographic rows by category:")
print(cdc_subgroups["demographic_category"].value_counts().to_string())

