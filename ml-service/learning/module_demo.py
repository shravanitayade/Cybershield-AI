from text_utils import clean_text, count_words

message = "  Congratulations! Claim Your Prize!  "

cleaned = clean_text(message)

print("Cleaned message:", cleaned)
print("Number of words:", count_words(cleaned))