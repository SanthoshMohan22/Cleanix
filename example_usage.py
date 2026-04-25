"""
example_usage.py
----------------
End-to-end demonstration of the Cleanix library.

Run from the project root:
    python example_usage.py
"""
from __future__ import annotations

import json
import logging

import pandas as pd

from cleanix import (
    CleaningConfig,
    calculate_quality_metrics,
    clean,
    format_quality_report,
    profile_data,
    suggest_cleaning,
)

# ── Optional: enable logging to see what the pipeline is doing ──────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

# ═══════════════════════════════════════════════════════════════════════════════
# 1.  Build a messy demo DataFrame
#     (replace with: df = pd.read_csv("your_file.csv"))
# ═══════════════════════════════════════════════════════════════════════════════

raw_data = {
    "employee_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 3, 5],       # rows 10+11 are dupes
    "age":         [28, 34, None, 45, 29, 34, None, 52, 31, 300, 22, 29],  # 300 = outlier
    "salary":      ["55000", "72000", "61000", None, "48000",
                    "72000", "83000", "90000", "52000", "95000", "61000", "48000"],
    "department":  ["Eng", "HR", "Eng", "Sales", "HR",
                    "HR", "Eng", "Sales", "Sales", "Eng", "Eng", "HR"],
    "join_date":   ["2019-06-01", "2018-03-15", "2021-01-20", "2020-09-10",
                    "2022-05-30", "2018-03-15", "2021-07-11", "2017-12-01",
                    "2023-02-14", "2016-08-08", "2021-01-20", "2022-05-30"],
    "score":       [88, 92, None, 76, 88, 92, None, 95, 78, 500, 85, 88],  # 500 = outlier
    "notes":       [None] * 12,   # completely empty → will be dropped
    "region":      ["North", "South", "East", "West", "North",
                    "South", "East", "North", "West", "East", "East", "North"],
}

df_raw = pd.DataFrame(raw_data)

print("=" * 60)
print("RAW DATAFRAME")
print("=" * 60)
print(df_raw.to_string())
print(f"\nShape: {df_raw.shape}")

# ═══════════════════════════════════════════════════════════════════════════════
# 2.  Preview suggestions BEFORE cleaning
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("PRE-CLEAN SUGGESTIONS")
print("=" * 60)
suggestions = suggest_cleaning(df_raw)
for s in suggestions:
    tag = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(s["priority"], "⚪")
    col = f"[{s['column']}]" if s["column"] else "[global]"
    print(f"  {tag} {col:20s}  {s['message']}")

# ═══════════════════════════════════════════════════════════════════════════════
# 3.  Inspect column profiles
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("COLUMN PROFILES")
print("=" * 60)
profiles = profile_data(df_raw)
for col, info in profiles.items():
    print(
        f"  {col:20s}  dtype={info['dtype']:12s}  "
        f"missing={info['missing_pct']:.0%}  unique={info['unique_count']:4d}  "
        f"samples={info['sample_values'][:3]}"
    )

# ═══════════════════════════════════════════════════════════════════════════════
# 4.  Custom configuration example
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("CUSTOM CONFIGURATION")
print("=" * 60)

custom_config = CleaningConfig(
    missing_drop_threshold=0.3,       # Drop columns with >30% missing
    outlier_iqr_factor=2.0,           # More lenient outlier detection
    numeric_conversion_threshold=0.7, # Lower threshold for numeric conversion
    verbose=True,
)
print(f"  missing_drop_threshold      : {custom_config.missing_drop_threshold:.0%}")
print(f"  outlier_iqr_factor          : {custom_config.outlier_iqr_factor}")
print(f"  numeric_conversion_threshold: {custom_config.numeric_conversion_threshold:.0%}")

# ═══════════════════════════════════════════════════════════════════════════════
# 5.  Run the cleaning pipeline — default config
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("RUNNING clean() — DEFAULT CONFIG")
print("=" * 60)

cleaned_df, report = clean(df_raw)

print("\nCLEANED DATAFRAME")
print(cleaned_df.to_string())
print(f"\nShape: {cleaned_df.shape}")
print()
print(report.summary())

# ═══════════════════════════════════════════════════════════════════════════════
# 6.  Run with custom config
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("RUNNING clean() — CUSTOM CONFIG")
print("=" * 60)

cleaned_custom, report_custom = clean(df_raw, custom_config)
print(f"\nShape: {cleaned_custom.shape}")
print()
print(report_custom.summary())

# ═══════════════════════════════════════════════════════════════════════════════
# 7.  Quality metrics
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("DATA QUALITY METRICS")
print("=" * 60)
metrics = calculate_quality_metrics(df_raw, cleaned_df)
print(format_quality_report(metrics))

# ═══════════════════════════════════════════════════════════════════════════════
# 8.  Export results
# ═══════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("EXPORTING RESULTS")
print("=" * 60)

cleaned_df.to_csv("cleaned_output.csv", index=False)
print("✓ Saved cleaned data      → cleaned_output.csv")

with open("cleaning_report.json", "w") as f:
    f.write(report.to_json())
print("✓ Saved cleaning report   → cleaning_report.json")

with open("quality_metrics.json", "w") as f:
    json.dump(metrics, f, indent=2, default=str)
print("✓ Saved quality metrics   → quality_metrics.json")

print("\n" + "=" * 60)
print("DONE! Try it with your own data:")
print("  df = pd.read_csv('your_file.csv')")
print("  cleaned_df, report = clean(df)")
print("  print(report.summary())")
print("=" * 60)
