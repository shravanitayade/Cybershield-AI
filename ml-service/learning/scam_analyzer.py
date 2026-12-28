def analyze_message(message):
    suspicious_phrases = [
        "pay immediately",
        "claim your prize",
        "account blocked",
        "verification fee",
        "share your otp"
    ]

    cleaned_message = message.strip().lower()

    detected_phrases = []

    for phrase in suspicious_phrases:
        if phrase in cleaned_message:
            detected_phrases.append(phrase)

    return {
        "message": message,
        "detected_phrases": detected_phrases,
        "match_count": len(detected_phrases)
    }


user_message = input("Enter a message to analyze: ")

if not user_message.strip():
    print("Error: Message cannot be empty.")
else:
    result = analyze_message(user_message)

    print("\n--- Analysis Result ---")
    print("Detected phrases:", result["detected_phrases"])
    print("Number of matches:", result["match_count"])

    if result["match_count"] > 0:
        print("Review the message carefully.")
    else:
        print("No listed phrases detected. Safety is unknown.")