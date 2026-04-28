import requests
import time

time.sleep(2)  # Wait for server

try:
    response = requests.get('http://127.0.0.1:5000/', timeout=5)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print("SUCCESS - Server is working!")
        print(f"Content length: {len(response.text)} bytes")
    else:
        print(f"ERROR {response.status_code}")
        print(response.text[:500])
except Exception as e:
    print(f"Connection failed: {e}")
