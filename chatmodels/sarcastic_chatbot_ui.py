import streamlit as st
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# Load API keys from .env file
load_dotenv()

# Set page configuration
st.set_page_config(
    page_title="SarcaBot - Your Moodswinger AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .stDeployButton { visibility: hidden; }
    
    /* Global background */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%) !important;
    }
    
    /* Main block container */
    [data-testid="stMainBlockContainer"] {
        max-width: 900px !important;
        margin: 0 auto !important;
        padding: 0 !important;
    }
    
    /* Remove padding from columns */
    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 0 !important;
    }
    
    /* Header styling */
    .header-box {
        background: rgba(147, 112, 219, 0.1);
        border: 2px solid rgba(147, 112, 219, 0.4);
        border-radius: 20px;
        padding: 3rem 2rem;
        text-align: center;
        margin: 2rem 2rem 1rem 2rem;
        backdrop-filter: blur(10px);
        animation: slideDown 0.6s ease-out;
    }
    
    .header-title {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(135deg, #9370db 0%, #7b68ee 50%, #6a5acd 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        letter-spacing: -2px;
    }
    
    .header-subtitle {
        font-size: 1.1rem;
        color: #b0b0b0;
        font-style: italic;
        margin-top: 0.5rem;
        font-weight: 300;
    }
    
    /* Chat messages area */
    .chat-wrapper {
        background: rgba(147, 112, 219, 0.05);
        border: 1px solid rgba(147, 112, 219, 0.2);
        border-radius: 16px;
        margin: 0 2rem 1.5rem 2rem;
        padding: 2rem;
        min-height: 550px;
        max-height: 600px;
        overflow-y: auto;
        backdrop-filter: blur(10px);
        display: flex;
        flex-direction: column;
        gap: 1.2rem;
    }
    
    .empty-state {
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 500px;
        color: rgba(224, 224, 224, 0.4);
        font-size: 1.1rem;
        text-align: center;
    }
    
    .message-row {
        display: flex;
        margin-bottom: 0.5rem;
        animation: msgFadeIn 0.4s ease-out;
    }
    
    .message-row.user {
        justify-content: flex-end;
    }
    
    .message-box {
        max-width: 75%;
        padding: 1.2rem 1.6rem;
        border-radius: 14px;
        word-wrap: break-word;
        line-height: 1.6;
        font-size: 0.95rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    .message-box.user-msg {
        background: linear-gradient(135deg, #9370db 0%, #7b68ee 100%);
        color: #ffffff;
        border-bottom-right-radius: 4px;
        font-weight: 500;
    }
    
    .message-box.bot-msg {
        background: rgba(147, 112, 219, 0.15);
        color: #e0e0e0;
        border: 1px solid rgba(147, 112, 219, 0.4);
        border-bottom-left-radius: 4px;
    }
    
    /* Input section */
    .input-wrapper {
        background: rgba(147, 112, 219, 0.08);
        border: 2px solid rgba(147, 112, 219, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0 2rem 2rem 2rem;
        backdrop-filter: blur(10px);
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.06) !important;
        border: 1px solid rgba(147, 112, 219, 0.4) !important;
        color: #e0e0e0 !important;
        font-size: 1rem !important;
        padding: 14px 18px !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: rgba(224, 224, 224, 0.5) !important;
    }
    
    .stTextInput > div > div > input:focus {
        border: 1px solid rgba(147, 112, 219, 0.9) !important;
        box-shadow: 0 0 25px rgba(147, 112, 219, 0.4) !important;
        background: rgba(255, 255, 255, 0.09) !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #9370db 0%, #7b68ee 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 14px 28px !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 16px rgba(147, 112, 219, 0.5) !important;
        width: 100% !important;
        height: 50px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 28px rgba(147, 112, 219, 0.6) !important;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) !important;
    }
    
    /* Footer */
    .footer-text {
        text-align: center;
        color: rgba(224, 224, 224, 0.35);
        font-size: 0.8rem;
        margin-bottom: 2rem;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(147, 112, 219, 0.05);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(147, 112, 219, 0.5);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(147, 112, 219, 0.7);
    }
    
    /* Animations */
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes msgFadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="you are a very sad AI agent")
    ]

if "model" not in st.session_state:
    st.session_state.model = init_chat_model(
        model="llama-3.3-70b-versatile",
        model_provider="groq",
        temperature=0
    )

# Header
st.markdown("""
<div class="header-box">
    <h1 class="header-title">🤖 SarcaBot</h1>
    <p class="header-subtitle">"Because serious conversations are overrated"</p>
</div>
""", unsafe_allow_html=True)

# Chat display area
chat_placeholder = st.container()

with chat_placeholder:
    # Display all messages (except the system message)
    has_messages = len(st.session_state.messages) > 1
    
    if has_messages:
        st.markdown('<div class="chat-wrapper">', unsafe_allow_html=True)
        
        for message in st.session_state.messages[1:]:  # Skip system message
            if isinstance(message, HumanMessage):
                st.markdown(f"""
                <div class="message-row user">
                    <div class="message-box user-msg">{message.content}</div>
                </div>
                """, unsafe_allow_html=True)
            elif isinstance(message, AIMessage):
                st.markdown(f"""
                <div class="message-row">
                    <div class="message-box bot-msg">{message.content}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="chat-wrapper">
            <div class="empty-state">
                💬 Start a conversation! Ask me anything...
            </div>
        </div>
        """, unsafe_allow_html=True)

# Input section
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([5, 1], gap="small")

with col1:
    user_input = st.text_input(
        "message",
        placeholder="Ask me something... I promise to be sarcastically helpful 😏",
        label_visibility="collapsed"
    )

with col2:
    send_button = st.button("Send", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Process user input
if send_button and user_input.strip():
    # Add user message to history
    st.session_state.messages.append(HumanMessage(content=user_input))
    
    # Get AI response
    response = st.session_state.model.invoke(st.session_state.messages)
    
    # Add AI message to history
    st.session_state.messages.append(AIMessage(content=response.content))
    
    # Rerun to display new messages
    st.rerun()

# Footer
st.markdown("""
<div class="footer-text">
    ✨ Powered by Groq & LLaMA 3.3 70B
</div>
""", unsafe_allow_html=True)