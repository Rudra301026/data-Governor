import requests
import sys

def verify_login(email, password):
    url = "http://localhost:5000/api/auth/login"
    payload = {
        "email": email,
        "password": password
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print(f"Login Successful! Token received: {response.json().get('token')[:10]}...")
            sys.exit(0)
        else:
            print(f"Login Failed: {response.status_code} - {response.text}")
            sys.exit(1)
    except Exception as e:
        print(f"Error connecting to server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python verify_login.py <email> <password>")
        sys.exit(1)
    
    verify_login(sys.argv[1], sys.argv[2])
