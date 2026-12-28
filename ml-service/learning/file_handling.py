from pathlib import Path

file_path = Path(__file__).parent / "practice_messages.txt"

message = "Congratulations! Pay a fee to claim your prize."

with open(file_path, "w", encoding="utf-8") as file:
    file.write(message)

print("Message saved successfully.")

with open(file_path, "r", encoding="utf-8") as file:
    saved_message = file.read()

print("Saved message:", saved_message)