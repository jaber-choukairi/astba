
import requests
import random
import string
import time

BASE_URL = "http://127.0.0.1:8000"

def random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def test_role(role, expected_redirect_fragment):
    print(f"--- Testing Role: {role} ---")
    email = f"test_{role}_{random_string()}@example.com"
    password = "password123"
    nom = f"Test{role}"
    prenom = "User"

    session = requests.Session()
    
    # Signup
    signup_url = f"{BASE_URL}/signup"
    data = {
        "email": email,
        "password": password,
        "nom": nom,
        "prenom": prenom,
        "role": role
    }

    try:
        print(f"Signing up as {email}...")
        response = session.post(signup_url, data=data, allow_redirects=True) # Follow redirects!
        
        print(f"Final Status Code: {response.status_code}")
        print(f"Final URL: {response.url}")
        
        if response.status_code != 200:
            print(f"FAILURE: Did not return 200 OK. Status: {response.status_code}")
            with open("error_response.html", "w", encoding="utf-8") as f:
                f.write(response.text)
            print("Response Body saved to error_response.html")
            return False
            
        if expected_redirect_fragment not in response.url:
             print(f"FAILURE: URL {response.url} does not contain '{expected_redirect_fragment}'")
             return False
             
        # Check for 500 error text in body (some servers return 200 but print stack trace in body if debug)
        if "Internal Server Error" in response.text:
            print("FAILURE: 'Internal Server Error' found in response body.")
            return False
            
        print("SUCCESS")
        return True

    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    roles = [
        ("formateur", "/formateur/dashboard"),
        ("admin", "/admin/dashboard"),
        ("chef_formation", "/chef/dashboard"),
        ("responsable", "/responsable/dashboard")
    ]
    
    for role, expected in roles:
        if not test_role(role, expected):
            print(f"!!! CRITICAL FAILURE FOR ROLE: {role} !!!")
            break
        print("\n")

if __name__ == "__main__":
    main()
