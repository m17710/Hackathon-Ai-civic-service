import os

import requests

BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")


def health_check():
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    response.raise_for_status()
    return response.json()


def submit_complaint(payload):
    response = requests.post(f"{BASE_URL}/complaints/", json=payload, timeout=10)
    response.raise_for_status()
    return response.json()


def get_complaints():
    response = requests.get(f"{BASE_URL}/complaints/", timeout=10)
    response.raise_for_status()
    return response.json()


def get_analytics_summary():
    response = requests.get(f"{BASE_URL}/analytics/summary", timeout=10)
    response.raise_for_status()
    return response.json()
