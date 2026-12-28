import pandas as pd

data = {
    "message": [
        "Claim your prize",
        "Meeting at 3 PM",
        "Pay a verification fee",
        "Your order is delivered"
    ],
    "label": [
        "Scam",
        "Not scam",
        "Scam",
        "Not scam"
    ]
}

df = pd.DataFrame(data)

# print(df)
#print(df["message"])
# print(df["label"])

# df["message_length"] = df["message"].str.len()
# print(df)

scam_messages = df[df["label"] == "Scam"]
print(scam_messages)