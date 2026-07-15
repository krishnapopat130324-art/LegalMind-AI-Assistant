import streamlit as st
from utils import get_llm
import time

# ============================================
# PAGE CONFIG
# ============================================
st.set_page_config(
    page_title="LegalMind - AI Legal Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS - PREMIUM ANIMATED THEME
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700;900&family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Animations */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideInLeft {
        from { opacity: 0; transform: translateX(-40px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    @keyframes slideInRight {
        from { opacity: 0; transform: translateX(40px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    @keyframes shimmer {
        0% { background-position: -200% center; }
        100% { background-position: 200% center; }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.05); opacity: 0.8; }
    }
    
    /* Main background */
    .stApp {
        background: linear-gradient(145deg, #f8f5f0 0%, #f0ebe4 50%, #e8e0d6 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Header */
    .custom-header {
        text-align: center;
        padding: 40px 20px 30px 20px;
        background: rgba(255, 255, 255, 0.4);
        backdrop-filter: blur(20px);
        border-radius: 30px;
        margin-bottom: 30px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        animation: fadeInUp 0.8s ease-out;
    }
    
    .custom-header h1 {
        font-family: 'Playfair Display', serif;
        font-size: 3.5rem;
        font-weight: 900;
        margin: 0;
        background: linear-gradient(135deg, #1a1410 30%, #c9a84c 70%, #1a1410 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: shimmer 6s linear infinite;
    }
    
    .custom-header .subtitle {
        font-size: 0.85rem;
        font-weight: 300;
        color: #8b7a69;
        letter-spacing: 6px;
        text-transform: uppercase;
    }
    
    .custom-header .gold-line {
        width: 80px;
        height: 3px;
        background: linear-gradient(to right, transparent, #c9a84c, transparent);
        margin: 20px auto 0 auto;
        border-radius: 2px;
        animation: pulse 3s ease-in-out infinite;
    }
    
    /* Stats Row */
    .stats-row {
        display: flex;
        justify-content: center;
        gap: 30px;
        margin: 20px 0 30px 0;
        flex-wrap: wrap;
    }
    
    .stat-item {
        text-align: center;
        padding: 10px 25px;
        background: rgba(255, 255, 255, 0.5);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        border: 1px solid rgba(201, 168, 76, 0.1);
        transition: all 0.3s ease;
    }
    
    .stat-item:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(201, 168, 76, 0.08);
    }
    
    .stat-number {
        font-family: 'Playfair Display', serif;
        font-size: 1.6rem;
        font-weight: 700;
        color: #c9a84c;
        display: block;
    }
    
    .stat-label {
        font-size: 0.7rem;
        color: #8b7a69;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Chat Messages */
    .chat-message-user {
        background: white;
        border-radius: 18px 18px 6px 18px;
        padding: 16px 22px;
        margin: 10px 0 10px auto;
        max-width: 80%;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04);
        border: 1px solid rgba(201, 168, 76, 0.08);
        animation: slideInRight 0.6s ease-out;
        font-family: 'Inter', sans-serif;
        color: #1a1410;
    }
    
    .chat-message-assistant {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(10px);
        border-radius: 18px 18px 18px 6px;
        padding: 20px 26px;
        margin: 10px 0;
        max-width: 85%;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04);
        border-left: 4px solid #c9a84c;
        animation: slideInLeft 0.6s ease-out;
        font-family: 'Inter', sans-serif;
        color: #1a1410;
    }
    
    /* Input */
    .stChatInput > div {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(20px) !important;
        border-radius: 24px !important;
        border: 1px solid rgba(201, 168, 76, 0.15) !important;
        box-shadow: 0 8px 40px rgba(0, 0, 0, 0.04) !important;
        padding: 6px 10px !important;
    }
    
    .stChatInput > div:focus-within {
        border-color: #c9a84c !important;
        box-shadow: 0 8px 50px rgba(201, 168, 76, 0.12) !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.85) !important;
        backdrop-filter: blur(30px) !important;
        border-right: 1px solid rgba(201, 168, 76, 0.08) !important;
    }
    
    .sidebar-header {
        font-family: 'Playfair Display', serif;
        font-size: 1.4rem;
        font-weight: 700;
        color: #1a1410;
        text-align: center;
        padding: 10px 0;
        border-bottom: 2px solid rgba(201, 168, 76, 0.15);
        margin-bottom: 16px;
    }
    
    .sidebar-header span {
        color: #c9a84c;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 20px 0 10px 0;
        border-top: 1px solid rgba(201, 168, 76, 0.08);
        margin-top: 30px;
        font-family: 'Inter', sans-serif;
        font-size: 0.7rem;
        color: #b0a392;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    
    .footer span {
        color: #c9a84c;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================
st.markdown("""
<div class="custom-header">
    <h1>LegalMind</h1>
    <div class="subtitle">Intelligent Legal Assistant</div>
    <div class="gold-line"></div>
</div>
""", unsafe_allow_html=True)

# ============================================
# STATS ROW
# ============================================
st.markdown("""
<div class="stats-row">
    <div class="stat-item">
        <span class="stat-number">⚡</span>
        <span class="stat-label">Lightning Fast</span>
    </div>
    <div class="stat-item">
        <span class="stat-number">🔒</span>
        <span class="stat-label">100% Private</span>
    </div>
    <div class="stat-item">
        <span class="stat-number">⚖️</span>
        <span class="stat-label">Legal Grade</span>
    </div>
    <div class="stat-item">
        <span class="stat-number">✨</span>
        <span class="stat-label">AI Powered</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-header">
        ⚜️ <span>Settings</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    model_choice = st.selectbox(
        "🤖 Select Model",
        [
            "⚡ llama3.2:1b (Fast)",
            "🚀 tinyllama:1.1b (Faster)",
            "🔥 smollm:360m (Ultra Fast)"
        ],
        index=0
    )
    
    model_map = {
        "⚡ llama3.2:1b (Fast)": "llama3.2:1b",
        "🚀 tinyllama:1.1b (Faster)": "tinyllama:1.1b-chat-v0.6-q4_0",
        "🔥 smollm:360m (Ultra Fast)": "smollm:360m"
    }
    
    st.markdown("---")
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(201,168,76,0.05), rgba(201,168,76,0.02)); 
                padding: 16px 20px; 
                border-radius: 16px; 
                border: 1px solid rgba(201,168,76,0.1);">
        <p style="font-size: 0.8rem; color: #6b5e4f; margin: 0; line-height: 1.6;">
            <strong style="color: #1a1410;">⚖️ LegalMind Pro</strong><br>
            <span style="font-size: 0.75rem; color: #8b7a69;">
                Powered by <strong style="color: #c9a84c;">Ollama</strong><br>
                Open Source • Private • Local
            </span>
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# MAIN LOGIC - FIXED VERSION
# ============================================
# Initialize LLM
llm = get_llm()

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"""
        <div class="chat-message-user">
            {message["content"]}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message-assistant">
            {message["content"]}
        </div>
        """, unsafe_allow_html=True)

# Chat input
prompt = st.chat_input("Ask a legal question...")

if prompt:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f"""
    <div class="chat-message-user">
        {prompt}
    </div>
    """, unsafe_allow_html=True)
    
    # Get response
    with st.spinner("⚖️ LegalMind is thinking..."):
        selected_model = model_map[model_choice]
        
        # Update model if changed
        if hasattr(llm, 'model') and llm.model != selected_model:
            from langchain_community.llms import Ollama
            llm = Ollama(model=selected_model)
        
        # Get response from LLM
        response = llm.invoke(f"Answer this legal question concisely and professionally: {prompt}")
    
    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.markdown(f"""
    <div class="chat-message-assistant">
        {response}
    </div>
    """, unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================
st.markdown("""
<div class="footer">
    ✦ LegalMind • AI Legal Assistant ✦<br>
    <span style="font-size: 0.6rem; letter-spacing: 3px; opacity: 0.6;">
        Built with ❤️ using LangGraph + Ollama
    </span>
</div>
""", unsafe_allow_html=True)