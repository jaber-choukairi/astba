
import requests

def test_dashboard():
    url = "http://127.0.0.1:8000/responsable/dashboard"
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        if response.status_code != 200:
            print("FAILURE: Dashboard returned error status.")
            print(response.text[:1000]) # Print first 1000 chars of error
        else:
            print("SUCCESS: Dashboard loaded successfully.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_dashboard()
