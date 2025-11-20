"""
AI Chatbot - Conversational Chat Interface
Powered by Google Gemini (Free API)
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app)

# Configure Gemini API
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# Store conversations per session
conversations = {}


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/start', methods=['POST'])
def start_chat():
    """Start a new chat session"""
    try:
        data = request.json
        session_id = data.get('sessionId')
        
        if not session_id:
            return jsonify({'error': 'Missing sessionId'}), 400
        
        # Initialize conversation
        conversations[session_id] = []
        
        # Start message
        greeting = """Hi! 👋 I'm your AI assistant. I can help you with questions about anything - AI, business, technology, career advice, or just have a casual chat. 

What would you like to talk about today?"""
        
        return jsonify({
            'message': greeting,
            'sessionId': session_id
        })
    
    except Exception as e:
        print(f"Error in start_chat: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages with real AI"""
    try:
        data = request.json
        session_id = data.get('sessionId')
        message = data.get('message')
        
        if not session_id or not message:
            return jsonify({'error': 'Missing sessionId or message'}), 400
        
        # Initialize session if needed
        if session_id not in conversations:
            conversations[session_id] = []
        
        conversation_history = conversations[session_id]
        
        # Add user message to history
        conversation_history.append({
            'role': 'user',
            'parts': [message]
        })
        
        # Get AI response using Gemini
        try:
            model = genai.GenerativeModel('gemini-pro')
            
            # Build chat history for context
            chat = model.start_chat(history=conversation_history)
            
            # Send message and get response
            response = chat.send_message(message)
            assistant_message = response.text
            
            # Add assistant response to history
            conversation_history.append({
                'role': 'model',
                'parts': [assistant_message]
            })
            
            return jsonify({
                'message': assistant_message,
                'sessionId': session_id
            })
        
        except Exception as e:
            # Fallback if API fails
            error_msg = str(e)
            if "API key" in error_msg or "not set" in error_msg:
                return jsonify({
                    'error': 'API key not configured. Check your .env file.',
                    'hint': 'Get free Gemini API key from https://makersuite.google.com/app/apikey'
                }), 500
            raise
    
    except Exception as e:
        print(f"Error in chat: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/clear', methods=['POST'])
def clear_chat():
    """Clear chat history and start fresh"""
    try:
        data = request.json
        session_id = data.get('sessionId')
        
        if session_id in conversations:
            del conversations[session_id]
        
        return jsonify({'success': True})
    
    except Exception as e:
        print(f"Error in clear_chat: {str(e)}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    if not GEMINI_API_KEY:
        print("⚠️  WARNING: GEMINI_API_KEY not set in .env file")
        print("Get a free API key from: https://makersuite.google.com/app/apikey")
        print("Then add it to your .env file")
    
    print("Starting AI Chatbot Server...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, host='localhost', port=5000)
