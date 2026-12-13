import requests
import os
import time
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FORTYGUARD_API_KEY")

url = "https://api.fortyguard.com/v1/heatmap"

headers = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

payload = {
    "polygon_aoi": {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [-112.080, 33.440],
                        [-112.065, 33.440],
                        [-112.065, 33.455],
                        [-112.080, 33.455],
                        [-112.080, 33.440]
                    ]]
                }
            }
        ]
    },
    "date_time": {
        "start_date": "2025-09-20",
        "start_time": "14:00",
        "filter_type": 1
    },
    "granularity": 100
}

start = time.perf_counter()

response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=60
)

end = time.perf_counter()

print("Status Code:", response.status_code)
print("Response Time:", round(end - start, 2), "seconds")

print("\nAPI Response:")

try:
    result = response.json()
    print(json.dumps(result, indent=4))
except ValueError:
    print(response.text)