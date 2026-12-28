from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parents[2]

csv_path = project_root / "data" / "sample" / "messages.csv"

df = pd.read_csv(csv_path)

print("Dataset loaded successfully!")

print("\nFirst five rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nLabel counts:")
print(df["label"].value_counts())

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

df["message_length"] = df["message"].str.len()

print("\nMessage lengths:")
print(df[["message", "message_length"]])

print("\nAverage message length:")
print(df["message_length"].mean())

print("\nAverage length by label:")
print(df.groupby("label")["message_length"].mean())

# Work on a copy so the original DataFrame stays unchanged.
clean_df = df.copy()

# Remove rows without a message or label.
clean_df = clean_df.dropna(subset=["message", "label"])

# Remove rows with empty or whitespace-only messages.
clean_df = clean_df[
    clean_df["message"].str.strip() != ""
].copy()

# Remove exact duplicate rows.
clean_df = clean_df.drop_duplicates(
    subset=["message", "label"]
)

print("\nRows after cleaning:", len(clean_df))

output_path = project_root / "data" / "sample" / "messages_cleaned.csv"

clean_df.to_csv(output_path, index=False)

print("Cleaned dataset saved to:", output_path)