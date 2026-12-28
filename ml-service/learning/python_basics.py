# Datatype and variable
# project_name = "CyberShield AI"
# total_scans = 25
# risk_score = 0.85
# is_suspicious = True

# print("Project:", project_name)
# print("Total scans:", total_scans)
# print("Risk score:", risk_score)
# print("Suspicious:", is_suspicious)

# print(type(project_name))
# print(type(total_scans))
# print(type(risk_score))
# print(type(is_suspicious))

# if-else condition
# risk_score = 85
# if risk_score >= 70:
#     print("High Risk")
# elif risk_score >= 40:
#     print("Medium Risk")
# else:
#     print("Low Risk")

# Function
# def categorize_risk(score):
#     if score >= 70:
#         return "High Risk"
#     elif score >= 40:
#         return "Medium Risk"
#     else:
#         return "Low Risk"


# print(categorize_risk(85))
# print(categorize_risk(55))
# print(categorize_risk(15))


url = "https://example.com/login"

url_length = len(url)

print("Submitted URL:", url)
print("URL length:", url_length)

if url_length > 50:
    print("This is a long URL.")
else:
    print("This is a short URL.")