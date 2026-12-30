from pathlib import Path
import pandas as pd

# Find the root folder of CyberShield AI.
project_root = Path(__file__).resolve().parents[2]

# Locate the original dataset.
dataset_path = project_root / "data" / "raw" / "SMSSpamCollection"

# Load the tab-separated dataset.
df = pd.read_csv(
    dataset_path,
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="utf-8"
)

# Explore the dataset.
print("Total messages:", len(df))

print("\nDataset shape:")
print(df.shape)

print("\nFirst five rows:")
print(df.head())

print("\nMessage categories:")
print(df["label"].value_counts())

print("\nMissing values:")
print(df.isna().sum())

print("\nExact duplicate rows:")
print(df.duplicated().sum())

# Check if the same message text has different labels.
conflicting_messages = (
    df.groupby("message")["label"].nunique() > 1
).sum()

print("\nMessages with conflicting labels:")
print(conflicting_messages)

# Remove duplicate rows while preserving the original DataFrame.
clean_df = df.drop_duplicates().copy()

print("\nRows after removing exact duplicates:")
print(len(clean_df))

print("\nLabel distribution after cleaning:")
print(clean_df["label"].value_counts())

# Create a folder for processed datasets
processed_dir = project_root / "data" / "processed"
processed_dir.mkdir(parents=True, exist_ok=True)

# Save cleaned data to a CSV file
cleaned_path = processed_dir / "sms_cleaned.csv"

clean_df.to_csv(cleaned_path, index=False)

print("Cleaned dataset saved successfully!")