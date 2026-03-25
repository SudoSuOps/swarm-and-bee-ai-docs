"""Download training data samples"""
import requests

API = "https://api.swarmandbee.ai"
KEY = "sb_live_your_key"

# Get presigned download URL
resp = requests.get(f"{API}/api/data/sample?domain=cre",
                    headers={"Authorization": f"Bearer {KEY}"})
data = resp.json()

if data["ok"]:
    print(f"Download URL: {data['download_url']}")
    print(f"Expires in: {data['expires_in']}s")
