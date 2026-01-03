#!/usr/bin/env python3
"""Test script to verify registration endpoint works"""

import requests
import json

def test_registration():
    url = "http://localhost:8000/api/v1/auth/register"
    
    data = {
        "email": "test@example.com",
        "password": "test1234",
        "full_name": "Test User"
    }
    
    print("Testing registration endpoint...")
    print(f"URL: {url}")
    print(f"Data: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data, timeout=5)
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        
        if response.text:
            print(f"Response Body: {response.text}")
            try:
                print(f"JSON Response: {json.dumps(response.json(), indent=2)}")
            except:
                pass
        else:
            print("Response Body: (empty)")
            
        if response.status_code == 201:
            print("\n✅ Registration successful!")
        else:
            print(f"\n❌ Registration failed with status {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("\n❌ Cannot connect to backend. Is it running on http://localhost:8000?")
    except requests.exceptions.Timeout:
        print("\n❌ Request timed out. Backend might be hanging.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    test_registration()

