from pathlib import Path
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Locate the main CyberShield AI project folder.
project_root = Path(__file__).resolve().parents[2]

# Load only the original training dataset.
train_path = project_root / "data" / "processed" / "sms_train.csv"
df = pd.read_csv(train_path)

# Separate messages and their labels.
X_train = df["message"]
y_train = df["label"]

# Create the selected pipeline.
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train on all original training messages.
model.fit(X_train, y_train)

# Create a folder to store the trained model.
model_dir = project_root / "ml-service" / "models"
model_dir.mkdir(parents=True, exist_ok=True)

# Save the trained pipeline.
model_path = model_dir / "sms_spam_baseline.joblib"
joblib.dump(model, model_path)

print("Training completed successfully!")
print("Training messages:", len(df))
print("Selected spam threshold: 0.30")
print("Model saved to:", model_path)