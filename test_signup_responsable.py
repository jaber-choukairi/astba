
import requests
import random
import string

def random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def test_signup():
    email = f"test_{random_string()}@example.com"
    password = "password123"
    nom = "Test"
    prenom = "User"
    role = "responsable"  # Testing the new role support

    url = "http://127.0.0.1:8000/signup"
    data = {
        "email": email,
        "password": password,
        "nom": nom,
        "prenom": prenom,
        "role": role
    }

    try:
        # Note: allow_redirects=False to see the 303 redirect
        response = requests.post(url, data=data, allow_redirects=False)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 303:
            location = response.headers.get("Location")
            print(f"Redirect Location: {location}")
            if location == "/responsable/dashboard":
                print("SUCCESS: Signup redirected to correct dashboard.")
            else:
                print(f"FAILURE: Redirected to wrong location: {location}")
        elif response.status_code == 200:
             print("FAILURE: Signup returned 200 (validation error?)")
             print(response.text[:500])
        else:
            print(f"FAILURE: Unexpected status code: {response.status_code}")
            print(response.text[:500])

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_signup()
