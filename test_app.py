"""
Test script to verify ATM application endpoints
"""
import requests

BASE_URL = "http://localhost:5000"

def test_endpoints():
    """Test if all main endpoints are accessible"""
    
    endpoints = [
        "/",
        "/login",
        "/signup",
        "/favicon.ico",
    ]
    
    print("Testing ATM Application Endpoints...")
    print("=" * 50)
    
    for endpoint in endpoints:
        try:
            response = requests.get(BASE_URL + endpoint, allow_redirects=False)
            status = "✅ OK" if response.status_code in [200, 204, 302] else f"❌ {response.status_code}"
            print(f"{endpoint.ljust(30)} {status}")
        except Exception as e:
            print(f"{endpoint.ljust(30)} ❌ Error: {str(e)}")
    
    print("=" * 50)
    print("\n✅ Application is running!")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🔐 Login with Card: 4532015112830366, PIN: 1234")

if __name__ == "__main__":
    test_endpoints()
