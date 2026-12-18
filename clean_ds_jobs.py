import re
import numpy as np
import pandas as pd

# Step 1 & 2: Load raw data
df = pd.read_csv(
    r"C:\Users\Dell\.gemini\antigravity\scratch\data-cleaning-task\archive\Uncleaned_DS_jobs.csv"
)

# Step 3: Deduplication & Column Management
df = df.drop(columns=["index", "Competitors"])
df = df.drop_duplicates()
df = df.rename(columns={
    "Job Title": "job_title",
    "Salary Estimate": "salary_estimate",
    "Job Description": "job_description",
    "Rating": "rating",
    "Company Name": "company_name",
    "Location": "location",
    "Headquarters": "headquarters",
    "Size": "size",
    "Founded": "founded",
    "Type of ownership": "type_of_ownership",
    "Industry": "industry",
    "Sector": "sector",
    "Revenue": "revenue",
})

# Step 4: Missing Value Handling (replace -1 placeholders)
df = df.replace([-1, "-1"], np.nan)

cat_cols = ["headquarters", "size", "type_of_ownership", "industry", "sector", "revenue"]
for col in cat_cols:
    df[col] = df[col].fillna("Unknown")

df["founded"] = df["founded"].fillna(df["founded"].median()).astype("int64")
df["rating"] = df["rating"].fillna(df["rating"].median())

# Step 5: Data Type Correction & Format Standardization
# Remove trailing rating from company_name (e.g. "Healthfirst\n3.1" -> "Healthfirst")
df["company_name"] = df["company_name"].astype(str).str.split("\n").str[0].str.strip()

# Parse salary_estimate (e.g. "$137K-$171K (Glassdoor est.)") into min/max/avg (in $K)
def parse_salary(val):
    nums = re.findall(r"\d+", str(val))
    if len(nums) >= 2:
        low, high = int(nums[0]), int(nums[1])
        return low, high, (low + high) / 2.0
    return np.nan, np.nan, np.nan

parsed = df["salary_estimate"].apply(parse_salary)
df["min_salary_k"] = [p[0] for p in parsed]
df["max_salary_k"] = [p[1] for p in parsed]
df["avg_salary_k"] = [p[2] for p in parsed]

text_cols = ["job_title", "job_description", "location", "headquarters", "size",
             "type_of_ownership", "industry", "sector", "revenue"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# Step 6: Validate & Export
assert df.isna().sum().sum() == 0, "Found missing values!"
assert df.duplicated().sum() == 0, "Found duplicate rows!"

output_path = r"C:\Users\Dell\.gemini\antigravity\scratch\data-cleaning-task\cleaned_ds_jobs.csv"
df.to_csv(output_path, index=False)

print("All validation checks passed!")
print("Final shape:", df.shape)
print("Saved cleaned dataset to:", output_path)
