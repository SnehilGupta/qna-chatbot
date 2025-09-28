"""
Test script for the Q&A Chatbot application.
"""

import os
import sys
from dotenv import load_dotenv

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import openai
        print("✅ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
    except ImportError as e:
        print(f"❌ python-dotenv import failed: {e}")
        return False
    
    return True

def test_database():
    """Test database functionality."""
    print("\nTesting database...")
    
    try:
        from database import DatabaseManager
        db = DatabaseManager("test_chatbot.db")
        
        # Test session creation
        test_session = "test_session_123"
        db.create_session(test_session)
        
        # Test message adding
        db.add_message(test_session, "user", "Hello, this is a test message")
        db.add_message(test_session, "assistant", "Hello! This is a test response")
        
        # Test message retrieval
        messages = db.get_messages(test_session)
        assert len(messages) == 2, f"Expected 2 messages, got {len(messages)}"
        
        # Test session retrieval
        sessions = db.get_all_sessions()
        assert len(sessions) >= 1, f"Expected at least 1 session, got {len(sessions)}"
        
        # Clean up
        db.delete_session(test_session)
        os.remove("test_chatbot.db")
        
        print("✅ Database tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_environment():
    """Test environment setup."""
    print("\nTesting environment...")
    
    # Load environment variables
    load_dotenv()
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("⚠️  .env file not found - will use .env.example")
    
    # Check API key (don't print the actual key)
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key and api_key.startswith("sk-"):
        print("✅ OpenAI API key found in environment")
        return True
    else:
        print("⚠️  OpenAI API key not found or invalid")
        print("   Please set OPENAI_API_KEY in your .env file")
        return False

def test_chatbot():
    """Test chatbot functionality (requires API key)."""
    print("\nTesting chatbot...")
    
    # Check if API key is available
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or not api_key.startswith("sk-"):
        print("⏭️  Skipping chatbot test - no API key")
        return True
    
    try:
        from simple_chatbot import SimpleQAChatbot
        chatbot = SimpleQAChatbot()
        
        # Test basic response
        test_session = "test_session_chatbot"
        response = chatbot.get_response("Hello, can you help me?", test_session)
        
        assert response and len(response) > 0, "Empty response from chatbot"
        
        # Test conversation history
        history = chatbot.get_conversation_history(test_session)
        assert len(history) >= 2, f"Expected at least 2 messages in history, got {len(history)}"
        
        # Clean up
        chatbot.clear_session_history(test_session)
        
        print("✅ Chatbot tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Chatbot test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Running Q&A Chatbot Tests\n")
    
    tests = [
        test_imports,
        test_database,
        test_environment,
        test_chatbot
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your chatbot is ready to run.")
        print("   Run: streamlit run app.py")
    else:
        print("❌ Some tests failed. Please check the issues above.")
        if passed < 2:  # If basic imports/database fail
            print("   Try running: pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    main()