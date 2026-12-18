import pandas as pd

# Step 1 & 2: Load raw data
df = pd.read_csv(r"C:\Users\Dell\.gemini\antigravity\scratch\data-cleaning-task\organizations-100.csv")

# Step 3: Deduplication & Column Management
df = df.drop_duplicates()
df = df.drop(columns=["Index"])
df = df.rename(columns={
    "Organization Id": "organization_id",
    "Name": "name",
    "Website": "website",
    "Country": "country",
    "Description": "description",
    "Founded": "founded",
    "Industry": "industry",
    "Number of employees": "num_employees",
})

# Step 4: Missing Value Handling (defensive check)
df = df.dropna(subset=["organization_id", "name"])

# Step 5: Data Type Correction & Format Standardization
text_cols = ["organization_id", "name", "website", "country", "description", "industry"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

df["website"] = df["website"].str.lower()
df["founded"] = pd.to_numeric(df["founded"], errors="raise").astype("int64")
df["num_employees"] = pd.to_numeric(df["num_employees"], errors="raise").astype("int64")

# Step 6: Validate & Export
assert df.isna().sum().sum() == 0, "Found missing values!"
assert df.duplicated().sum() == 0, "Found duplicate rows!"
assert df["organization_id"].duplicated().sum() == 0, "Found duplicate organization_id!"
assert (df["num_employees"] > 0).all(), "Found non-positive employee counts!"

output_path = r"C:\Users\Dell\.gemini\antigravity\scratch\data-cleaning-task\cleaned_organizations_100.csv"
df.to_csv(output_path, index=False)

print("All validation checks passed!")
print("Final shape:", df.shape)
print("Saved cleaned dataset to:", output_path)
