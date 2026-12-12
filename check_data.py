# A tiny data checker for beginners.
# It reads fake_ae_data.csv and applies 3 rules.
import pandas as pd

# 1. Read the table. parse_dates turns text into real dates.
data = pd.read_csv(
    "fake_ae_data.csv",
    parse_dates=["ae_start", "ae_end", "first_dose_date"],
)

problems = []  # we collect every problem found in this list

# 2. Go through the table one row at a time.
for index, row in data.iterrows():

    # Rule 1: AE end date must not be before AE start date
    if row["ae_end"] < row["ae_start"]:
        problems.append((row["subject"], "End date is before start date"))

    # Rule 2: AE start must not be before the first dose
    if row["ae_start"] < row["first_dose_date"]:
        problems.append((row["subject"], "AE starts before first dose"))

    # Rule 3: Severity must not be empty
    if pd.isna(row["severity"]):
        problems.append((row["subject"], "Severity is missing"))
    
    # Rule 4: Severity must be Mild, Moderate or Severe
    allowed = ["Mild", "Moderate", "Severe"]
    if not pd.isna(row["severity"]) and row["severity"] not in allowed:
        problems.append((row["subject"], "Severity value is not allowed"))
# 3. Print the results.
print("Found", len(problems), "problems:\n")
for subject, message in problems:
    print("Subject", subject, "->", message)
