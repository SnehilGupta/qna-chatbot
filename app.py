import streamlit as st
import os
import uuid
from dotenv import load_dotenv
from datetime import datetime
from simple_chatbot import SimpleQAChatbot
from database import DatabaseManager
from logger_config import setup_logger, log_user_action, log_system_event, log_error

# Load environment variables
load_dotenv()

# Set up logging
logger = setup_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="Q&A Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border: 1px solid #e0e0e0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .timestamp {
        font-size: 0.8rem;
        color: #666;
        margin-top: 0.5rem;
    }
    .session-info {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables."""
    logger.info("🔄 Initializing Streamlit session state...")
    
    if "session_id" not in st.session_state:
        new_session_id = str(uuid.uuid4())
        st.session_state.session_id = new_session_id
        logger.info(f"🆕 Created new session ID: {new_session_id[:8]}...")
        log_system_event(logger, "SESSION_CREATED", f"id={new_session_id[:8]}")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
        logger.info("💬 Initialized empty message list")
    
    if "chatbot" not in st.session_state:
        try:
            logger.info("🤖 Initializing chatbot instance...")
            st.session_state.chatbot = SimpleQAChatbot()
            logger.info("✅ Chatbot initialized successfully in session state")
            log_system_event(logger, "CHATBOT_INITIALIZED")
        except ValueError as e:
            logger.error(f"❌ Failed to initialize chatbot: {e}")
            log_error(logger, "initialize_session_state", e)
            st.error(f"Error initializing chatbot: {e}")
            st.error("Please make sure you have set your OpenAI API key in the .env file.")
            st.stop()

def load_conversation_history():
    """Load conversation history from database."""
    if "chatbot" in st.session_state:
        messages = st.session_state.chatbot.get_conversation_history(st.session_state.session_id)
        st.session_state.messages = [
            st.session_state.chatbot.format_message_for_display(msg) for msg in messages
        ]

def display_message(message, key):
    """Display a chat message with proper styling."""
    role = message["role"]
    content = message["content"]
    timestamp = message.get("timestamp", "")
    
    css_class = "user-message" if role == "user" else "assistant-message"
    role_display = "You" if role == "user" else "Assistant"
    
    st.markdown(f"""
    <div class="chat-message {css_class}">
        <strong>{role_display}:</strong><br>
        {content}
        <div class="timestamp">{timestamp}</div>
    </div>
    """, unsafe_allow_html=True)

def sidebar_content():
    """Display sidebar content."""
    st.sidebar.title("💬 Chat History")
    
    # Current session info
    st.sidebar.markdown(f"""
    <div class="session-info">
        <strong>Current Session:</strong><br>
        {st.session_state.session_id[:8]}...
    </div>
    """, unsafe_allow_html=True)
    
    # Session management
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        if st.button("🆕 New Session", key="new_session"):
            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.messages = []
            st.rerun()
    
    with col2:
        if st.button("🗑️ Clear History", key="clear_history"):
            if "chatbot" in st.session_state:
                st.session_state.chatbot.clear_session_history(st.session_state.session_id)
                st.session_state.messages = []
                st.rerun()
    
    # Display all sessions
    if "chatbot" in st.session_state:
        sessions = st.session_state.chatbot.get_all_sessions()
        
        if sessions:
            st.sidebar.subheader("All Sessions")
            for session in sessions[:10]:  # Show last 10 sessions
                session_display = f"{session['session_id'][:8]}... ({session['message_count']} msgs)"
                if st.sidebar.button(session_display, key=f"session_{session['session_id']}"):
                    st.session_state.session_id = session['session_id']
                    load_conversation_history()
                    st.rerun()
    
    # Statistics
    if "chatbot" in st.session_state and st.session_state.messages:
        st.sidebar.subheader("📊 Statistics")
        st.sidebar.write(f"Messages in current session: {len(st.session_state.messages)}")
        
        total_sessions = len(st.session_state.chatbot.get_all_sessions())
        st.sidebar.write(f"Total sessions: {total_sessions}")

def main():
    """Main application function."""
    logger.info("🚀 Starting Q&A Chatbot application (OpenAI-powered)...")
    log_system_event(logger, "APP_STARTED")
    
    st.title("🤖 Q&A Chatbot with Message History")
    st.markdown("Ask me anything! I'll remember our conversation.")
    st.caption("🤖 Powered exclusively by OpenAI GPT-3.5-turbo")
    
    # Show logging status in sidebar
    with st.sidebar:
        st.markdown("---")
        with st.expander("📋 System Logs", expanded=False):
            st.info("✅ Logging system active")
            st.write("🗂️ **Log files location:** `logs/`")
            st.write(f"📅 **Today's log:** `chatbot_{datetime.now().strftime('%Y%m%d')}.log`")
            st.write("🔍 **Log levels:** DEBUG, INFO, WARNING, ERROR")
            
            if st.button("📊 View Recent Logs"):
                log_user_action(logger, "VIEW_LOGS_REQUESTED")
                try:
                    log_file = f"logs/chatbot_{datetime.now().strftime('%Y%m%d')}.log"
                    if os.path.exists(log_file):
                        with open(log_file, 'r') as f:
                            lines = f.readlines()
                            recent_lines = lines[-10:]  # Last 10 lines
                        st.code('\n'.join(recent_lines), language='log')
                        logger.info("📊 Recent logs displayed to user")
                    else:
                        st.warning("No log file found for today")
                except Exception as e:
                    st.error(f"Error reading logs: {e}")
                    log_error(logger, "main", e)
    
    # Initialize session state
    logger.info("⚙️ Initializing application components...")
    initialize_session_state()
    
    # Load conversation history if available
    if not st.session_state.messages:
        logger.info("📚 Loading conversation history...")
        load_conversation_history()
    else:
        logger.info(f"💬 Found {len(st.session_state.messages)} existing messages in session")
    
    # Sidebar
    sidebar_content()
    
    # Main chat interface
    chat_container = st.container()
    
    # Display chat messages
    with chat_container:
        if st.session_state.messages:
            for i, message in enumerate(st.session_state.messages):
                display_message(message, key=f"msg_{i}")
        else:
            st.info("👋 Start a conversation by typing a message below!")
    
    # Chat input
    with st.container():
        user_input = st.chat_input("Type your message here...", key="chat_input")
        
        if user_input:
            logger.info(f"💭 User input received: '{user_input[:50]}...'")
            log_user_action(logger, "MESSAGE_SUBMITTED", f"length={len(user_input)}")
            
            # Add user message to display
            user_message = {
                "role": "user", 
                "content": user_input,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            st.session_state.messages.append(user_message)
            logger.info("📝 User message added to session state")
            
            # Get response from chatbot
            with st.spinner("🤔 Thinking..."):
                try:
                    logger.info("🔄 Requesting response from chatbot...")
                    response = st.session_state.chatbot.get_response(user_input, st.session_state.session_id)
                    
                    # Add assistant response to display
                    assistant_message = {
                        "role": "assistant",
                        "content": response,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    st.session_state.messages.append(assistant_message)
                    logger.info(f"🤖 Assistant response added: '{response[:50]}...'")
                    log_user_action(logger, "RESPONSE_RECEIVED", f"response_length={len(response)}")
                    
                except Exception as e:
                    logger.error(f"❌ Error getting chatbot response: {e}")
                    log_error(logger, "main", e)
                    st.error(f"Error getting response: {e}")
            
            # Rerun to update the display
            logger.info("🔄 Rerunning Streamlit to update display")
            st.rerun()
    
    # Instructions
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        **Features:**
        - Ask questions and get intelligent responses
        - Conversation history is automatically saved
        - Switch between different chat sessions
        - Clear history when needed
        
        **Tips:**
        - The chatbot remembers the context of your conversation
        - You can start a new session for different topics
        - All conversations are stored locally in a SQLite database
        
        **Setup:**
        1. Make sure you have your OpenAI API key in the `.env` file
        2. Install dependencies: `pip install -r requirements.txt`
        3. Run the app: `streamlit run app.py`
        """)

if __name__ == "__main__":
    main()