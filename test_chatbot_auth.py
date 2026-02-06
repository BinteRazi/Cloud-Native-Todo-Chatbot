import requests
import json
import time

def test_chatbot_with_mock_auth():
    """
    Test the chatbot API with a mock authentication token
    similar to what the frontend would generate
    """
    
    # Create a mock JWT token (this mimics what the frontend AuthContext would create)
    # In the actual frontend, it creates a token like: `mock-jwt-token-for-${email}`
    mock_email = "test@example.com"
    mock_token = f"mock-jwt-token-for-{mock_email}"
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {mock_token}'
    }
    
    # Sample request to the chatbot
    payload = {
        "message": "Hello, can you help me create a task?",
        "conversation_id": None
    }
    
    try:
        print("Testing chatbot API with mock authentication...")
        print(f"Using mock token: {mock_token[:20]}...")
        
        # This assumes the backend is running on localhost:8000
        response = requests.post('http://localhost:8000/api/me/agent/chat', 
                                headers=headers, 
                                json=payload)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("\n✅ SUCCESS: Chatbot API is responding correctly!")
            data = response.json()
            print(f"Bot Response: {data.get('response', 'No response field')}")
            print(f"Conversation ID: {data.get('conversation_id', 'None')}")
            print(f"Tool Calls: {len(data.get('tool_calls', []))} calls")
            return True
        elif response.status_code == 401:
            print("\n❌ AUTHENTICATION ERROR: Invalid or expired token")
            print("Make sure your .env file has the correct configuration")
        elif response.status_code == 403:
            print("\n❌ FORBIDDEN: Access denied - check user permissions")
        elif response.status_code == 422:
            print("\n❌ VALIDATION ERROR: Request validation failed")
            print(f"Details: {response.text}")
        else:
            print(f"\n❌ UNEXPECTED STATUS: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ CONNECTION ERROR: Could not connect to the backend server.")
        print("Please ensure the backend is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ AN ERROR OCCURRED: {str(e)}")
    
    return False

def test_get_tools():
    """
    Test the tools endpoint to see what tools are available
    """
    # Create a mock JWT token
    mock_email = "test@example.com"
    mock_token = f"mock-jwt-token-for-{mock_email}"
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {mock_token}'
    }
    
    try:
        print("\nTesting tools endpoint...")
        response = requests.get('http://localhost:8000/api/me/agent/tools', 
                               headers=headers)
        
        print(f"Tools endpoint status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            tools = data.get('tools', [])
            print(f"Available tools: {len(tools)}")
            for i, tool in enumerate(tools[:3]):  # Show first 3 tools
                print(f"  {i+1}. {tool.get('name', 'Unknown')} - {tool.get('description', 'No description')}")
            if len(tools) > 3:
                print(f"  ... and {len(tools) - 3} more tools")
        else:
            print(f"Tools endpoint failed with status {response.status_code}")
            
    except Exception as e:
        print(f"Error testing tools endpoint: {str(e)}")

def main():
    print("="*60)
    print("CHATBOT FUNCTIONALITY TEST")
    print("="*60)
    
    success = test_chatbot_with_mock_auth()
    test_get_tools()
    
    print("\n" + "="*60)
    if success:
        print("🎉 CHATBOT IS WORKING PROPERLY!")
        print("\nTo use the chatbot in the application:")
        print("1. Make sure both backend (port 8000) and frontend (port 3000) servers are running")
        print("2. Open your browser and navigate to http://localhost:3000")
        print("3. The floating chatbot icon should appear in the bottom-right corner")
        print("4. Click it and start chatting with the AI assistant")
    else:
        print("⚠️  CHATBOT IS NOT WORKING PROPERLY")
        print("\nTroubleshooting steps:")
        print("1. Verify that the backend server is running on port 8000")
        print("2. Check that your .env file in the backend directory has the COHERE_API_KEY set")
        print("3. Make sure the frontend is running on port 3000")
        print("4. Check browser console for any frontend errors")
    print("="*60)

if __name__ == "__main__":
    main()