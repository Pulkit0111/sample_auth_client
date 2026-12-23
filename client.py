import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "http://127.0.0.1:8001"

url = f"{BASE_URL}/profile"

def get_token() -> str:
    token = os.getenv("DEMO_TOKEN")
    if not token:
        raise ValueError("Set DEMO_TOKEN in .env")
    
    return token


def get_profile(token: str) -> dict:
    response = requests.get(url, headers={"Authorization": f"Bearer {token}"}, timeout=10)
    response.raise_for_status()
    return response.json()


try:
    profile = get_profile(get_token())
    print(f"Signed in as {profile["login"]}")
except Exception as error:
    print(error)
    