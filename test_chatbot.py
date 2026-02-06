import requests
import json

# Test the chatbot API endpoint
def test_chatbot():
    # Assuming you have a valid JWT token for authentication
    # This would typically come from a login response
    headers = {
        'Content-Type': 'application/json',
        # Note: You'll need a valid JWT token to authenticate
        # 'Authorization': 'Bearer YOUR_VALID_JWT_TOKEN_HERE'
    }
    
    # Sample request to the chatbot
    payload = {
        "message": "Hello, can you help me create a task?",
        "conversation_id": None
    }
    
    try:
        # This assumes the backend is running on localhost:8000
        response = requests.post('http://localhost:8000/api/me/agent/chat', 
                                headers=headers, 
                                json=payload)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("\nChatbot API is responding correctly!")
            data = response.json()
            print(f"Bot Response: {data.get('response', 'No response field')}")
        elif response.status_code == 401:
            print("\nThe API requires authentication. You need to provide a valid JWT token.")
        else:
            print(f"\nThere was an issue with the request. Status code: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("Could not connect to the backend server. Please ensure it's running on http://localhost:8000")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    print("Testing the chatbot API endpoint...")
    test_chatbot()