import os
import openai
from typing import List, Dict
from database import DatabaseManager
from logger_config import setup_logger, log_function_entry, log_function_exit, log_error, log_api_call, log_user_action

class SimpleQAChatbot:
    """
    Simple Q&A Chatbot using OpenAI GPT models.
    
    This chatbot is designed to use ONLY OpenAI's API for responses.
    It maintains conversation history and provides context-aware responses.
    """
    
    def __init__(self, openai_api_key: str = None):
        """Initialize the Q&A chatbot with OpenAI API."""
        self.logger = setup_logger(__name__)
        
        log_function_entry(self.logger, "__init__")
        self.logger.info("🤖 Initializing SimpleQAChatbot (OpenAI-powered)...")
        
        # Get OpenAI API key
        self.api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            self.logger.error("❌ No OpenAI API key provided")
            self.logger.error("💡 Please set OPENAI_API_KEY in your .env file")
            raise ValueError("OpenAI API key is required")
        
        self.logger.info("🔑 OpenAI API key found, initializing client...")
        
        try:
            # Initialize OpenAI client (using OpenAI's official Python library)
            openai.api_key = self.api_key
            self.client = openai.OpenAI(api_key=self.api_key)
            self.logger.info("✅ OpenAI client initialized successfully")
            self.logger.info("🎯 Using OpenAI GPT-3.5-turbo model")
            
            # Initialize database for conversation history
            self.logger.info("💾 Initializing database connection...")
            self.db = DatabaseManager()
            
            # System prompt optimized for OpenAI GPT models
            self.system_prompt = """You are a helpful and knowledgeable Q&A assistant powered by OpenAI. 
            You provide accurate, concise, and helpful answers to user questions. 
            You maintain context from the conversation history to provide relevant responses.
            If you don't know something, you admit it rather than making up information.
            Keep your responses conversational but informative.
            You are designed to be helpful, harmless, and honest."""
            
            self.logger.info("🎯 System prompt configured")
            self.logger.info("✅ SimpleQAChatbot initialized successfully")
            log_function_exit(self.logger, "__init__")
            
        except Exception as e:
            log_error(self.logger, "__init__", e)
            self.logger.error(f"❌ Failed to initialize chatbot: {e}")
            raise
    
    def get_response(self, user_input: str, session_id: str) -> str:
        """Generate a response to user input using conversation history."""
        log_function_entry(self.logger, "get_response", session_id=session_id[:8], input_length=len(user_input))
        
        self.logger.info(f"🗣️ Processing user input: '{user_input[:50]}...' for session {session_id[:8]}...")
        log_user_action(self.logger, "MESSAGE_SENT", f"length={len(user_input)} chars")
        
        try:
            # Create session if it doesn't exist
            self.logger.info(f"🔄 Ensuring session {session_id[:8]}... exists")
            self.db.create_session(session_id)
            
            # Get conversation history
            self.logger.info("📚 Loading conversation history...")
            message_history = self.db.get_messages(session_id, limit=10)  # Last 10 messages
            self.logger.info(f"📖 Retrieved {len(message_history)} previous messages")
            
            # Build message chain for the API
            self.logger.info("🔧 Building message chain for API call...")
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add conversation history
            for i, msg in enumerate(message_history):
                messages.append({
                    "role": msg["role"], 
                    "content": msg["content"]
                })
                self.logger.debug(f"Added historical message {i+1}: {msg['role']}")
            
            # Add current user input
            messages.append({"role": "user", "content": user_input})
            self.logger.info(f"📝 Message chain built with {len(messages)} messages (including system prompt)")
            
            # Get response from OpenAI
            self.logger.info("🌐 Calling OpenAI API...")
            log_api_call(self.logger, "OpenAI GPT-3.5-turbo", "CALLING")
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            assistant_response = response.choices[0].message.content
            log_api_call(self.logger, "OpenAI GPT-3.5-turbo", "SUCCESS", f"response_length={len(assistant_response)}")
            self.logger.info(f"🤖 Generated response: '{assistant_response[:50]}...' (length: {len(assistant_response)} chars)")
            
            # Save user message and assistant response to database
            self.logger.info("💾 Saving conversation to database...")
            self.db.add_message(session_id, "user", user_input)
            self.db.add_message(session_id, "assistant", assistant_response)
            self.db.update_session_timestamp(session_id)
            
            self.logger.info("✅ Response generated and saved successfully")
            log_function_exit(self.logger, "get_response", assistant_response[:50])
            return assistant_response
            
        except Exception as e:
            log_error(self.logger, "get_response", e)
            log_api_call(self.logger, "OpenAI GPT-3.5-turbo", "FAILED", str(e))
            
            error_msg = f"Error generating response: {str(e)}"
            self.logger.error(f"❌ {error_msg}")
            
            fallback_response = "I apologize, but I'm having trouble processing your request right now. Please try again."
            self.logger.info(f"🔄 Returning fallback response: {fallback_response}")
            return fallback_response
    
    def get_conversation_history(self, session_id: str) -> List[Dict]:
        """Get the full conversation history for a session."""
        return self.db.get_messages(session_id)
    
    def clear_session_history(self, session_id: str) -> bool:
        """Clear history for a specific session."""
        return self.db.delete_session(session_id)
    
    def get_all_sessions(self) -> List[Dict]:
        """Get all available chat sessions."""
        return self.db.get_all_sessions()
    
    def clear_all_history(self) -> bool:
        """Clear all conversation history."""
        return self.db.clear_all_history()
    
    def format_message_for_display(self, message: Dict) -> Dict:
        """Format a message for display in the UI."""
        return {
            "role": "user" if message["role"] == "user" else "assistant",
            "content": message["content"],
            "timestamp": message["timestamp"]
        }