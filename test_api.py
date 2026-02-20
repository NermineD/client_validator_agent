"""Example test script to verify the API."""
import httpx
import asyncio


async def test_verify_endpoint():
    """Test the /verify endpoint with sample data."""
    base_url = "http://localhost:8000"
    
    # Test data
    payload = {
        "ip": "8.8.8.8",
        "email": "test@example.com",
        "phone": "+12025551234",
        "device": {
            "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "timezone": "America/New_York"
        }
    }
    
    try:
        async with httpx.AsyncClient() as client:
            # Health check
            response = await client.get(f"{base_url}/")
            print("Health check:", response.json())
            
            # Verification request
            response = await client.post(f"{base_url}/verify", json=payload)
            response.raise_for_status()
            result = response.json()
            
            print("\n=== Verification Result ===")
            print(f"Overall Score: {result['overall_score']}")
            print(f"Decision: {result['decision']}")
            print("\nIndividual Checks:")
            for check_name, check_data in result['checks'].items():
                print(f"  {check_name}: score={check_data['score']}")
            
    except httpx.HTTPError as e:
        print(f"HTTP Error: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("Testing Fraud Prevention API...")
    print("Make sure the server is running: uvicorn main:app --reload\n")
    asyncio.run(test_verify_endpoint())
