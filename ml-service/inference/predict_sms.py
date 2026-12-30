from pathlib import Path
import joblib


# Threshold selected during Lesson 11 validation.
SPAM_THRESHOLD = 0.30

# Find the saved model.
project_root = Path(__file__).resolve().parents[2]

model_path = (
    project_root
    / "ml-service"
    / "models"
    / "sms_spam_baseline.joblib"
)


def load_sms_model():
    """Load our previously trained SMS classifier."""

    if not model_path.is_file():
        raise FileNotFoundError(
            f"Saved model not found: {model_path}"
        )

    return joblib.load(model_path)


def analyze_message(model, message):
    """Predict spam or ham for one message."""

    # Find the spam class position.
    spam_index = list(model.classes_).index("spam")

    # Get the estimated spam probability.
    probabilities = model.predict_proba([message])
    spam_score = float(probabilities[0][spam_index])

    # Apply our selected threshold.
    if spam_score >= SPAM_THRESHOLD:
        prediction = "spam"
    else:
        prediction = "ham"

    # Return the results as a dictionary.
    return {
        "message": message,
        "prediction": prediction,
        "spam_score": spam_score,
        "threshold": SPAM_THRESHOLD
    }


def main():
    """Run the interactive terminal application."""

    try:
        model = load_sms_model()

    except FileNotFoundError as error:
        print("Error:", error)
        print("Run the model training script first.")
        return

    print("\n=== CYBERSHIELD AI — SMS CLASSIFIER ===")
    print("Type a message to analyze.")
    print("Type 'exit' to close the program.")

    while True:
        message = input("\nEnter message: ").strip()

        if message.lower() == "exit":
            print("CyberShield AI closed.")
            break

        if not message:
            print("Please enter a non-empty message.")
            continue

        result = analyze_message(model, message)

        print("\n--- Analysis Result ---")
        print("Prediction:", result["prediction"].upper())
        print(
            "Spam model score:",
            f'{result["spam_score"]:.3f}'
        )
        print("Threshold:", result["threshold"])
        print(
            "Note: This is a spam classification estimate, "
            "not a verified fraud verdict."
        )


if __name__ == "__main__":
    main()