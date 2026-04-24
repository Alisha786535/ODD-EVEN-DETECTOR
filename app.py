import streamlit as st
import time
import random

# Page configuration
st.set_page_config(
    page_title="✨ Odd or Even Magic ✨",
    page_icon="🔮",
    layout="centered"
)

# Custom CSS for dazzling effects
st.markdown("""
<style>
    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Main container styling */
    .main-header {
        text-align: center;
        padding: 2rem;
        background: rgba(255,255,255,0.1);
        border-radius: 20px;
        backdrop-filter: blur(10px);
        margin-bottom: 2rem;
        animation: fadeIn 1s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes glow {
        0%, 100% { text-shadow: 0 0 10px rgba(255,255,255,0.5); }
        50% { text-shadow: 0 0 30px rgba(255,255,255,0.8); }
    }
    
    /* Title styling */
    .dazzle-title {
        font-size: 3.5rem;
        font-weight: bold;
        background: linear-gradient(135deg, #ffd89b, #19547b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: glow 2s ease-in-out infinite;
    }
    
    /* Input field styling */
    .stNumberInput > div > div > input {
        background: rgba(255,255,255,0.95);
        border: 2px solid #ff6b6b;
        border-radius: 50px;
        font-size: 1.5rem;
        text-align: center;
        padding: 1rem;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #4ecdc4;
        box-shadow: 0 0 20px rgba(78,205,196,0.5);
        transform: scale(1.02);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #ff6b6b, #ee5a24);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        font-size: 1.2rem;
        font-weight: bold;
        border-radius: 50px;
        transition: all 0.3s ease;
        width: 100%;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        animation: none;
    }
    
    /* Result card styling */
    .result-card {
        background: rgba(255,255,255,0.95);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        margin-top: 2rem;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .even-text {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(135deg, #00b09b, #96c93d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: bounce 0.5s ease;
    }
    
    .odd-text {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(135deg, #ff6a00, #ee0979);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: bounce 0.5s ease;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(0,0,0,0.5);
        backdrop-filter: blur(10px);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: white;
        margin-top: 3rem;
        padding: 1rem;
        opacity: 0.8;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar with fun facts
with st.sidebar:
    st.markdown("### 🎲 Fun Facts")
    facts = [
        "Zero is even!",
        "The sum of two odds is even",
        "Even numbers end with 0,2,4,6,8",
        "Odd numbers end with 1,3,5,7,9"
    ]
    for fact in facts:
        st.info(fact)
    
    st.markdown("---")
    st.markdown("### 🎨 Theme")
    theme = st.radio("Choose vibe:", ["🌈 Rainbow", "🌙 Dark Magic", "✨ Neon Pop"])
    
    st.markdown("---")
    st.markdown("Made with ❤️ using Streamlit")

# Main content
st.markdown("""
<div class="main-header">
    <div class="dazzle-title">
        ✨ Odd or Even Detector ✨
    </div>
    <p style="color: white; font-size: 1.2rem; margin-top: 1rem;">
        Enter any number and witness the magic!
    </p>
</div>
""", unsafe_allow_html=True)

# Input section
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    number = st.number_input(
        "",
        value=None,
        placeholder="Enter your number here...",
        step=1,
        format="%d"
    )
    
    if st.button("🔮 Reveal the Magic 🔮", use_container_width=True):
        if number is not None:
            # Add loading effect
            with st.spinner("Calculating magic..."):
                time.sleep(0.5)
            
            # Check odd/even
            if number % 2 == 0:
                result_html = f"""
                <div class="result-card">
                    <div class="even-text">
                        ✨ {int(number)} is EVEN! ✨
                    </div>
                    <p style="font-size: 1.2rem; margin-top: 1rem;">
                        🎉 Perfect harmony! 🎉
                    </p>
                    <div style="font-size: 3rem; margin-top: 1rem;">
                        💫🌟✨
                    </div>
                </div>
                """
            else:
                result_html = f"""
                <div class="result-card">
                    <div class="odd-text">
                        ⚡ {int(number)} is ODD! ⚡
                    </div>
                    <p style="font-size: 1.2rem; margin-top: 1rem;">
                        🔥 Uniquely awesome! 🔥
                    </p>
                    <div style="font-size: 3rem; margin-top: 1rem;">
                        ⭐💫✨
                    </div>
                </div>
                """
            
            st.markdown(result_html, unsafe_allow_html=True)
            
            # Celebration effect
            if number % 2 == 0:
                st.balloons()
            else:
                st.snow()
        else:
            st.warning("⚠️ Please enter a number first! ⚠️")

# Quick select buttons
st.markdown("### 🎯 Quick Test Numbers")
cols = st.columns(5)
test_numbers = [1, 2, 10, 15, 42]

for idx, num in enumerate(test_numbers):
    with cols[idx]:
        if st.button(f"{num}", key=f"btn_{num}"):
            st.session_state.quick_num = num
            st.rerun()

# Handle quick select
if "quick_num" in st.session_state:
    number = st.session_state.quick_num
    if number % 2 == 0:
        st.markdown(f"""
        <div class="result-card">
            <div class="even-text">✨ {number} is EVEN! ✨</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="result-card">
            <div class="odd-text">⚡ {number} is ODD! ⚡</div>
        </div>
        """, unsafe_allow_html=True)
    del st.session_state.quick_num

# Footer
st.markdown("""
<div class="footer">
    ⚡ The magic of Python + Streamlit ⚡<br>
    Enter any integer and watch the transformation!
</div>
""", unsafe_allow_html=True)