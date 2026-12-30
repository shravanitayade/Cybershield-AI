from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

# Find the project root
project_root = Path(__file__).resolve().parents[2]

# Load the cleaned dataset
cleaned_path = project_root / "data" / "processed" / "sms_cleaned.csv"
df = pd.read_csv(cleaned_path)

# Split into training (80%) and testing (20%)
train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["label"]
)

# Print information
print("Training messages:", len(train_df))
print("Testing messages:", len(test_df))

print("\nTraining label distribution:")
print(train_df["label"].value_counts())

print("\nTesting label distribution:")
print(test_df["label"].value_counts())

# Save the split datasets
output_dir = project_root / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)

train_df.to_csv(output_dir / "sms_train.csv", index=False)
test_df.to_csv(output_dir / "sms_test.csv", index=False)

print("\nTraining and testing datasets saved successfully!")