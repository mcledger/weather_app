import requests

print("Fetching data...")
response = requests.get("https://api.github.com")
status = response.status_code
print(f"GitHub API Status: {status}")
