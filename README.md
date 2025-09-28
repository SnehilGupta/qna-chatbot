# 🤖 Q&A Chatbot with Message History

A modern, feature-rich Q&A chatbot built with Streamlit that maintains persistent conversation history and provides intelligent responses using **OpenAI's GPT models exclusively**.

![Chatbot Demo](https://img.shields.io/badge/Python-3.8+-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red) ![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5--Turbo-green) ![API](https://img.shields.io/badge/API-OpenAI_Only-orange)

## ✨ Features

- **Interactive Chat Interface**: Clean, responsive Streamlit UI with real-time messaging
- **Persistent Message History**: SQLite database storage for all conversations
- **Session Management**: Create multiple chat sessions and switch between them
- **Context Awareness**: Chatbot remembers conversation context for better responses
- **OpenAI Integration**: Uses GPT-3.5-turbo exclusively for high-quality responses
- **Comprehensive Logging**: Detailed logs for debugging and learning (perfect for beginners!)
- **Easy Setup**: Simple installation and configuration process
- **Responsive Design**: Works on desktop and mobile devices
- **Educational**: Extensive logging helps newcomers understand how the code works

## 🚀 Quick Start

### Option 1: Automatic Setup (Recommended)
```bash
# Make setup script executable and run it
chmod +x setup.sh
./setup.sh

# Edit .env file with your OpenAI API key
nano .env

# Run the application
./run.sh
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
# Edit .env and add your OpenAI API key

# Run the application
streamlit run app.py
```

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Internet connection for API calls

## 🏗️ Project Structure

```
qna-chatbot/
├── app.py                 # Main Streamlit application
├── simple_chatbot.py      # Core chatbot logic (simplified)
├── chatbot.py            # Advanced chatbot with LangChain (optional)
├── database.py           # SQLite database operations
├── config.py             # Configuration settings
├── logger_config.py      # Logging system configuration
├── logging_demo.py       # Logging demonstration script
├── test.py               # Test suite
├── requirements.txt      # Python dependencies
├── setup.sh              # Automatic setup script
├── run.sh                # Application launcher
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore rules
├── LOGGING_GUIDE.md     # Comprehensive logging guide for beginners
├── OPENAI_ONLY.md       # Documentation about OpenAI-only configuration
├── logs/                 # Directory for log files (created automatically)
└── README.md            # This file
```

## 🎯 Usage

1. **Start the Application**: Run `streamlit run app.py` or use `./run.sh`
2. **Ask Questions**: Type your questions in the chat input box
3. **View History**: Check the sidebar for conversation history and session management
4. **Manage Sessions**: 
   - Create new sessions for different topics
   - Switch between existing sessions
   - Clear session history when needed

## 🔧 Configuration

### Environment Variables (.env file)
```bash
# Required
OPENAI_API_KEY=sk-your-api-key-here

# Optional
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=1000
DATABASE_PATH=chatbot.db
MAX_HISTORY_MESSAGES=10
```

### Customization Options

- **Change AI Model**: Update `OPENAI_MODEL` in config.py
- **Adjust Response Style**: Modify `system_prompt` in simple_chatbot.py
- **Database Location**: Set `DATABASE_PATH` in .env file
- **UI Styling**: Edit CSS in app.py

## 📋 Understanding the Logs (Perfect for Beginners!)

This project includes extensive logging to help you understand what's happening:

### 🎓 Learning Mode
```bash
# Run the logging demo to understand how it works
python logging_demo.py

# Check the comprehensive logging guide
cat LOGGING_GUIDE.md
```

### 📊 Log Locations
- **Console**: Real-time logs while the app runs
- **Log Files**: `logs/chatbot_YYYYMMDD.log` (detailed daily logs)
- **In App**: Sidebar → "📋 System Logs" → "📊 View Recent Logs"

### 🔍 What You'll See
```
2025-09-29 14:30:25 | INFO | 🤖 Generated response: 'Hello! I'm doing well...'
2025-09-29 14:30:25 | INFO | 💾 DATABASE: INSERT on messages role=assistant  
2025-09-29 14:30:25 | INFO | ✅ Response generated and saved successfully
```

### 🎯 Log Types
- `🚀` System startup and initialization
- `👤` User actions (typing, clicking buttons)
- `🤖` AI processing and responses  
- `💾` Database operations
- `🌐` API calls to OpenAI
- `❌` Errors and how they're handled

**Perfect for beginners**: Follow the emojis to understand code flow! 🎉

## 🧪 Testing

Run the test suite to verify everything is working:
```bash
python test.py
```

The test will check:
- ✅ Required dependencies
- ✅ Database functionality
- ✅ Environment configuration
- ✅ Chatbot responses (if API key is configured)

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**: 
   - Run `pip install -r requirements.txt`
   - Ensure virtual environment is activated

2. **API Key Issues**:
   - Verify your OpenAI API key in .env file
   - Check that key starts with "sk-"
   - Ensure you have API credits

3. **Database Errors**:
   - Check file permissions in project directory
   - Delete chatbot.db and restart app

4. **Streamlit Issues**:
   - Update Streamlit: `pip install --upgrade streamlit`
   - Clear browser cache
   - Try different port: `streamlit run app.py --server.port 8502`

### Getting Help

- Check the test results: `python test.py`
- Review error messages in terminal
- Ensure all dependencies are installed
- Verify API key is valid and has credits

## 🤝 Contributing

Feel free to contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if needed
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🔗 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [SQLite Documentation](https://sqlite.org/docs.html)

---

**Happy Chatting! 🎉**