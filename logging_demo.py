"""
Logging Test Script - Demonstrates the logging system for beginners.

This script shows you how the logging system works by creating sample log entries.
Run this to see what different log levels look like.
"""

from logger_config import setup_logger, log_user_action, log_system_event, log_database_operation, log_api_call, log_error
import time

def demo_logging():
    """Demonstrate different types of logging."""
    
    # Set up logger
    logger = setup_logger(__name__)
    
    print("🎬 Starting Logging Demo...")
    print("📁 Check the 'logs/' folder for detailed log files!")
    print("=" * 60)
    
    # System events
    logger.info("🚀 Demo application starting...")
    log_system_event(logger, "DEMO_STARTED", "showing different log types")
    
    time.sleep(1)
    
    # User actions
    logger.info("👤 Simulating user interactions...")
    log_user_action(logger, "DEMO_MESSAGE_SENT", "content='Hello World'")
    log_user_action(logger, "BUTTON_CLICKED", "button=New Session")
    
    time.sleep(1)
    
    # Database operations
    logger.info("💾 Simulating database operations...")
    log_database_operation(logger, "INSERT", "messages", "role=user")
    log_database_operation(logger, "SELECT", "sessions", "limit=10")
    
    time.sleep(1)
    
    # API calls
    logger.info("🌐 Simulating API calls...")
    log_api_call(logger, "OpenAI GPT-3.5", "SUCCESS", "response_time=1.2s")
    log_api_call(logger, "OpenAI GPT-3.5", "RETRY", "first attempt timed out")
    
    time.sleep(1)
    
    # Different log levels
    logger.debug("🔍 This is a DEBUG message - shows detailed info")
    logger.info("ℹ️ This is an INFO message - general information")
    logger.warning("⚠️ This is a WARNING message - potential issue")
    logger.error("❌ This is an ERROR message - something went wrong")
    
    time.sleep(1)
    
    # Simulate an error
    try:
        # This will cause an error on purpose
        result = 1 / 0
    except ZeroDivisionError as e:
        log_error(logger, "demo_logging", e)
        logger.info("🔧 Error handled gracefully!")
    
    time.sleep(1)
    
    # Completion
    log_system_event(logger, "DEMO_COMPLETED", "all log types shown")
    logger.info("🎉 Logging demo completed successfully!")
    
    print("=" * 60)
    print("✅ Demo completed! Check these locations:")
    print(f"📄 Console: You saw the messages above")
    print(f"📁 Log file: logs/chatbot_{time.strftime('%Y%m%d')}.log")
    print("💡 Tip: Open the log file to see the detailed format!")

def explain_logging():
    """Explain what logging is for beginners."""
    
    logger = setup_logger(__name__)
    
    print("\n" + "=" * 60)
    print("📚 LOGGING EXPLAINED FOR BEGINNERS")
    print("=" * 60)
    
    explanations = [
        ("🎯 What is logging?", "Like keeping a diary of everything your app does"),
        ("🔍 Why do we log?", "To understand what happens when things work OR break"),
        ("📊 Log levels", "Different importance: DEBUG < INFO < WARNING < ERROR < CRITICAL"),
        ("📁 Where logs go", "Console (what you see) + Files (detailed records)"),
        ("🕐 When to check logs", "When debugging, learning, or monitoring your app"),
        ("👀 Reading logs", "Follow timestamps and emojis to understand the story"),
    ]
    
    for title, explanation in explanations:
        print(f"\n{title}")
        print(f"   → {explanation}")
        logger.info(f"📖 Explaining: {title} - {explanation}")
        time.sleep(0.5)
    
    print("\n🎓 Now you know the basics! Run your chatbot and watch the logs!")
    logger.info("🎓 Logging explanation completed")

if __name__ == "__main__":
    print("🤖 Q&A Chatbot - Logging System Demo")
    print("This script shows how logging works in the chatbot project.")
    print("Perfect for beginners to understand what's happening!")
    
    # Show explanation first
    explain_logging()
    
    print("\n" + "⏯️ " * 20)
    input("Press Enter to see the logging demo in action...")
    
    # Run the demo
    demo_logging()
    
    print("\n🎉 Demo finished! Now try running the main chatbot:")
    print("   python app.py")
    print("   (or: streamlit run app.py)")
    print("\nWatch the console and check the log files to see it in action! 🚀")