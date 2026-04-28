"""Test the app to see errors"""
import traceback
from app import app

app.config['TESTING'] = True
client = app.test_client()

try:
    response = client.get('/')
    print(f"Status Code: {response.status_code}")
    if response.status_code != 200:
        print("\nError Response:")
        print(response.get_data(as_text=True))
except Exception as e:
    print("Exception occurred:")
    traceback.print_exc()
