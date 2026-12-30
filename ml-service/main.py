from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# Our selected classification threshold.
SPAM_THRESHOLD = 0.30

# Find the saved model.
MODEL_PATH = (
    Path(__file__).resolve().parent
    / "models"
    / "sms_spam_baseline.joblib"
)

# Check that the file exists before loading it.
if not MODEL_PATH.is_file():
    raise RuntimeError(
        f"Saved model not found: {MODEL_PATH}"
    )

# Load our own trusted trained model once.
model = joblib.load(MODEL_PATH)

# Locate the spam probability column.
spam_index = list(model.classes_).index("spam")


# Create the FastAPI application.
app = FastAPI(
    title="CyberShield AI ML Service",
    description="SMS spam classification research API",
    version="0.1.0"
)


# Define the expected JSON request.
class MessageRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


# Home endpoint.
@app.get("/")
def home():
    return {
        "message": "Welcome to CyberShield AI ML Service"
    }


# Health-check endpoint.
@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "model_loaded": True
    }


# SMS prediction endpoint.
@app.post("/predict/sms")
def predict_sms(request: MessageRequest):

    # Remove extra spaces from the message.
    message = request.message.strip()

    # Reject messages that contain only spaces.
    if not message:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty or only spaces."
        )

    # Get probabilities for both classes.
    probabilities = model.predict_proba([message])

    # Extract the probability of spam.
    spam_score = float(
        probabilities[0][spam_index]
    )

    # Apply our selected threshold.
    if spam_score >= SPAM_THRESHOLD:
        prediction = "spam"
    else:
        prediction = "ham"

    # Send the result back as JSON.
    return {
        "prediction": prediction,
        "spam_score": round(spam_score, 4),
        "threshold": SPAM_THRESHOLD,
        "model_type": "sms_spam_baseline",
        "note": "Spam classification estimate, not a fraud verdict."
    }