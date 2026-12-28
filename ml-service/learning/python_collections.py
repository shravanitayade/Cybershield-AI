#List (can be modified) Mutable
# urls = [
#     "https://example.com/login",
#     "https://example.org/verify",
#     "https://example.net/account"
# ]
# urls.append("https://example.edu/home")
# print(urls)
# print(urls[0])
# print(urls[1])
# print(urls[2])
# print(len(urls))

#Loop (for)
# urls = [
#     "https://example.com/login",
#     "https://example.org/verify",
#     "https://example.net/account"
# ]

# for url in urls:
#     print("Checking URL:", url)
#     print("Length:", len(url))

#Loop (while) 
# count = 1

# while count <= 3:
#     print("Scan number:", count)
#     count += 1

#Tuples (cannot be modified) Immutable
# risk_levels = ("Low", "Medium", "High")

# print(risk_levels[0])
# print(risk_levels[2])

#Dictionary
scan_result = {
    "url": "https://example.com/login",
    "risk_score": 85,
    "risk_level": "High",
    "is_suspicious": True
}

print(scan_result["url"])
print(scan_result["risk_score"])
print(scan_result["risk_level"])

print(scan_result.get("unknown_field", "Not available"))