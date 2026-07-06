import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern glassmorphism & dark theme
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    /* Global styling */
    .stApp {
        background: radial-gradient(circle at 50% 50%, #141526 0%, #0a0b12 100%) !important;
        font-family: 'Outfit', sans-serif !important;
        color: #e2e8f0 !important;
    }

    /* Main titles */
    .main-title {
        background: linear-gradient(135deg, #a78bfa 0%, #38bdf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.8rem;
        text-align: center;
        margin-bottom: 0.1rem;
        letter-spacing: -0.03em;
        filter: drop-shadow(0px 2px 10px rgba(167, 139, 250, 0.2));
    }

    .subtitle {
        color: #94a3b8;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* Chat message container styling */
    [data-testid="stChatMessage"] {
        background: rgba(30, 41, 59, 0.4) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        padding: 1rem 1.25rem !important;
        margin-bottom: 1rem !important;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.25) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }

    [data-testid="stChatMessage"]:hover {
        border-color: rgba(167, 139, 250, 0.25) !important;
        box-shadow: 0 4px 30px rgba(167, 139, 250, 0.1) !important;
        transform: translateY(-2px);
    }

    /* Distinguish roles using border and subtle background tints */
    [data-testid="stChatMessage"][data-chat-message-role="user"] {
        background: rgba(139, 92, 246, 0.08) !important;
        border-left: 4px solid #8b5cf6 !important;
    }

    [data-testid="stChatMessage"][data-chat-message-role="assistant"] {
        background: rgba(6, 182, 212, 0.08) !important;
        border-left: 4px solid #06b6d4 !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #08090f !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
    }

    .sidebar-section-title {
        font-weight: 600;
        font-size: 1rem;
        color: #f1f5f9;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        padding-bottom: 0.25rem;
    }

    /* Thinking state animation */
    .thinking-container {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #06b6d4;
        font-weight: 500;
        padding: 0.25rem 0;
    }

    .thinking-dots {
        display: flex;
        gap: 4px;
        align-items: center;
    }

    .thinking-dot {
        width: 8px;
        height: 8px;
        background-color: #06b6d4;
        border-radius: 50%;
        animation: bounce 1.4s infinite ease-in-out both;
    }

    .thinking-dot:nth-child(1) { animation-delay: -0.32s; }
    .thinking-dot:nth-child(2) { animation-delay: -0.16s; }

    @keyframes bounce {
        0%, 80%, 100% { transform: scale(0.2); opacity: 0.4; }
        40% { transform: scale(1.0); opacity: 1; }
    }

    /* Custom scrollbars */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }

    ::-webkit-scrollbar-track {
        background: #0a0b12;
    }

    ::-webkit-scrollbar-thumb {
        background: rgba(167, 139, 250, 0.25);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: rgba(167, 139, 250, 0.45);
    }
    </style>
""", unsafe_allow_html=True)

# Main Title & Subtitle
st.markdown('<div class="main-title">Gemini AI Chatbot</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">A sleek conversational assistant powered by Google Gemini API</div>', unsafe_allow_html=True)

# Sidebar for settings & actions
with st.sidebar:
    st.markdown('<div class="sidebar-section-title">Actions</div>', unsafe_allow_html=True)
    
    # Reset Chat History button
    clear_chat = st.button("🗑️ Clear Chat History", use_container_width=True)

# Default Model configuration
MODEL_NAME = "gemini-2.5-flash"

# Initialize Session State
if "messages" not in st.session_state or clear_chat:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input and response generation
if user_prompt := st.chat_input("Ask Gemini anything..."):
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(user_prompt)
        
    # Add user message to session state history
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    
    # Retrieve API key from environment variable




    #api_key = os.getenv("GEMINI_API_KEY", "")
    
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = ""
    



    # Check if API Key is available
    if not api_key:
        with st.chat_message("assistant"):
            st.error("⚠️ Gemini API Key not found in environment configurations! Please check your server setup.")
    else:
        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            # Create a placeholder for the custom thinking indicator
            thinking_placeholder = st.empty()
            thinking_placeholder.markdown("""
                <div class="thinking-container">
                    <span>Thinking</span>
                    <div class="thinking-dots">
                        <div class="thinking-dot"></div>
                        <div class="thinking-dot"></div>
                        <div class="thinking-dot"></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            try:
                # Initialize the Google GenAI Client
                client = genai.Client(api_key=api_key)
                
                # Format session state messages to client-compatible Content objects
                # Chat session history expects role to be either 'user' or 'model' (instead of assistant)
                sdk_history = []
                for msg in st.session_state.messages[:-1]: # exclude the current user prompt
                    sdk_history.append(
                        types.Content(
                            role="user" if msg["role"] == "user" else "model",
                            parts=[types.Part.from_text(text=msg["content"])]
                        )
                    )
                
                # Create a chat session with the conversation history context
                chat = client.chats.create(
                    model=MODEL_NAME,
                    history=sdk_history
                )
                
                # Send the user query to get assistant response
                response = chat.send_message(user_prompt)
                
                # Remove thinking indicator
                thinking_placeholder.empty()
                
                # Render the final response in markdown
                st.markdown(response.text)
                
                # Add assistant response to session state history
                st.session_state.messages.append({"role": "assistant", "content": response.text})
                
            except Exception as e:
                thinking_placeholder.empty()
                st.error(f"❌ Error communicating with Gemini API: {str(e)}")

