# test_search.py
import requests

BASE = "http://127.0.0.1:5000"

# Test 1: Search for "learn"
# print("=== Search: learn ===")
# response = requests.get(f"{BASE}/tasks/search?q=learn")
# print(f"Status: {response.status_code}")
# print(f"Results: {len(response.json())}")
# for task in response.json():
#     print(f"  - {task['task']}")

r = requests.put(f"{BASE}/tasks/1", json={"task": "Updated task only", "assigned": "Corvan"})
print("After task update:", r.json())