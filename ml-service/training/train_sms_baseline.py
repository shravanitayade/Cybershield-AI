from pathlib import Path
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

# Find the main project folder
project_root = Path(__file__).resolve().parents[2]

# Locate our prepared datasets
train_path = project_root / "data" / "processed" / "sms_train.csv"
test_path = project_root / "data" / "processed" / "sms_test.csv"

# Load training and testing data
train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

# Separate input messages from correct labels
X_train = train_df["message"]
y_train = train_df["label"]

X_test = test_df["message"]
y_test = test_df["label"]

# Create our machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train using only training data
model.fit(X_train, y_train)

# Predict labels for previously unseen test messages
predictions = model.predict(X_test)

# Evaluate the model
print("Classification report:")
print(classification_report(y_test, predictions))

print("\nConfusion matrix (ham, spam):")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["ham", "spam"]
))