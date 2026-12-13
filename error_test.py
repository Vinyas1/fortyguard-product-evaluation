import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FORTYGUARD_API_KEY")

url = "https://api.fortyguard.com/v1/status/invalid-id"

headers = {
    "api-key": API_KEY
}

print("===== TEST 1: INVALID ACTIVITY ID =====")

response = requests.get(url, headers=headers, timeout=30)

print("HTTP Status:", response.status_code)
print(response.text)

print("\n===== TEST 2: INVALID API KEY =====")

url = (
    "https://api.fortyguard.com/v1/status/"
    "87df8b9f-e500-4d8d-8bd2-0d5f13a6acbf"
)

headers = {
    "api-key": "invalid_api_key"
}

response = requests.get(url, headers=headers, timeout=30)

print("HTTP Status:", response.status_code)
print(response.text)