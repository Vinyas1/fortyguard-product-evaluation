import requests
import os
import json
import time
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FORTYGUARD_API_KEY")

activity_id = input("Enter heatmap activity ID: ").strip()

url = f"https://api.fortyguard.com/v1/status/{activity_id}"

headers = {
    "api-key": API_KEY
}

for i in range(60):

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    print("HTTP Status Code:", response.status_code)

    if response.status_code != 200:
        print(response.text)
        break

    result = response.json()

    data = result.get("data", {})
    status = data.get("status", "unknown").lower()

    print("Task Status:", status)

    if status in ("completed", "succeeded"):

        print("\nHeatmap generated successfully!")

        with open("heatmap_result.json", "w") as file:
            json.dump(result, file, indent=4)

        print("Results saved to heatmap_result.json")
        print("Available fields:", list(data.keys()))
        break

    elif status in ("failed", "error"):
        print(json.dumps(result, indent=4))
        break

    else:
        print("Waiting for results...")
        time.sleep(5)

else:
    print("Polling limit reached.")