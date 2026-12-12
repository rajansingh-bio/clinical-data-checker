# Clinical Data Checker

A small beginner project that checks adverse event (AE) data from a clinical trial for common data entry mistakes, the same kind of checks a clinical data manager runs before a database lock.

> **All data in this repository is fake.** It was made up for practice and contains no real patient or trial information.

## What it does

The script reads a table of adverse events and applies three simple rules to every row:

1. The AE end date must not be before the AE start date.
2. The AE start date must not be before the first dose date.
3. Severity must not be empty.

It prints every problem it finds, so a data manager can review it and decide whether to raise a query to the site. The script only finds problems. It never changes data or makes decisions.

## Files

| File | Purpose |
|---|---|
| `check_data.py` | The checker script |
| `fake_ae_data.csv` | Fake practice data with mistakes planted on purpose |

## How to run it

1. Install [Python](https://www.python.org/downloads/).
2. Install pandas:
   ```
   pip install pandas
   ```
3. Put both files in the same folder.
4. Run:
   ```
   python check_data.py
   ```

## Example output

```
Found 6 problems:

Subject 102 -> End date is before start date
Subject 103 -> AE starts before first dose
Subject 104 -> Severity is missing
Subject 106 -> End date is before start date
Subject 108 -> AE starts before first dose
Subject 108 -> Severity is missing
```

## Why this project exists

I am learning clinical data management and Python. The goal is to understand how rule-based data checks work, then slowly add more rules and, later, AI to help draft clear and non-leading queries, with a human always making the final decision.

## Roadmap

- [ ] Add a rule: severity must be Mild, Moderate, or Severe
- [ ] Add lab value range checks
- [ ] Save the problems to a query log file (CSV)
- [ ] Draft a polite, non-leading query text for each problem
- [ ] Add tests that confirm each rule catches what it should

## Disclaimer

This is a learning project. It is not validated software and must not be used on real clinical trial data.
