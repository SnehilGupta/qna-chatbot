import os
from typing import List, Dict
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from database import DatabaseManager

class QAChatbot:
    def __init__(self, openai_api_key: str = None):
        """Initialize the Q&A chatbot."""
        self.api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")
        
        # Initialize OpenAI client
        self.llm = ChatOpenAI(
            openai_api_key=self.api_key,
            model_name="gpt-3.5-turbo",
            temperature=0.7,
            max_tokens=1000
        )
        
        # Initialize database
        self.db = DatabaseManager()
        
        # System prompt for the chatbot
        self.system_prompt = """You are a helpful and knowledgeable Q&A assistant. 
        You provide accurate, concise, and helpful answers to user questions. 
        You maintain context from the conversation history to provide relevant responses.
        If you don't know something, you admit it rather than making up information.
        Keep your responses conversational but informative."""
    
    def get_response(self, user_input: str, session_id: str) -> str:
        """Generate a response to user input using conversation history."""
        try:
            # Create session if it doesn't exist
            self.db.create_session(session_id)
            
            # Get conversation history
            message_history = self.db.get_messages(session_id, limit=10)  # Last 10 messages
            
            # Build message chain for the LLM
            messages = [SystemMessage(content=self.system_prompt)]
            
            # Add conversation history
            for msg in message_history:
                if msg["role"] == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
            
            # Add current user input
            messages.append(HumanMessage(content=user_input))
            
            # Get response from LLM
            response = self.llm(messages)
            
            # Save user message and assistant response to database
            self.db.add_message(session_id, "user", user_input)
            self.db.add_message(session_id, "assistant", response.content)
            self.db.update_session_timestamp(session_id)
            
            return response.content
            
        except Exception as e:
            error_msg = f"Error generating response: {str(e)}"
            print(error_msg)
            return "I apologize, but I'm having trouble processing your request right now. Please try again."
    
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