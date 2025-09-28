#!/bin/bash

# Q&A Chatbot Run Script

echo "🚀 Starting Q&A Chatbot..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "✅ Virtual environment activated"
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "❌ Please edit .env file and add your OpenAI API key, then run again."
    exit 1
fi

# Check if OpenAI API key is set
if ! grep -q "OPENAI_API_KEY=sk-" .env; then
    echo "❌ OpenAI API key not found in .env file."
    echo "   Please edit .env file and add your OpenAI API key."
    exit 1
fi

# Run the Streamlit app
echo "🤖 Launching chatbot application..."
streamlit run app.py