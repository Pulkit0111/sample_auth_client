import requests
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = "http://127.0.0.1:8001"

url = f"{BASE_URL}/profile"

token = os.getenv("DEMO_TOKEN")

auth_headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=auth_headers, timeout=10)

print(response.status_code)

print(response.json())