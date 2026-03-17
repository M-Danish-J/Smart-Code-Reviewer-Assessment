import streamlit as st
import openai
from dotenv import load_dotenv
import os

# Load environment variables if present
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Smart Code Reviewer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a premium look
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stTextArea textarea {
        background-color: #1e1e1e;
        color: #d4d4d4;
        font-family: 'Courier New', Courier, monospace;
        border-radius: 10px;
        border: 1px solid #333;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #4b6cb7 0%, #182848 100%);
        color: white;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
        transition: transform 0.2s ease;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    .review-card {
        background-color: #1a1c23;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #4b6cb7;
        margin-bottom: 20px;
    }
    h1, h2, h3 {
        color: #4b6cb7;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar for API Key and Settings
with st.sidebar:
    st.title("Settings")
    api_key = st.text_input("OpenAI API Key", type="password", help="Enter your OpenAI API key to enable reviews.")
    st.info("Your API key is only used for this session and not stored.")
    
    st.divider()
    model = st.selectbox("Model", ["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"], index=0)
    temperature = st.slider("Readability Focus", 0.0, 1.0, 0.3)

# Header
st.title("🤖 Smart Code Reviewer")
st.markdown("### Elevate your code before the human review.")
st.write("Paste your code snippet below to get an AI-powered review on readability, structure, and maintainability.")

# Main input area
code_to_review = st.text_area("Paste your code here:", height=300, placeholder="def example_function():\n    pass")

# Review Logic
if st.button("Review Code"):
    if not api_key:
        st.error("Please enter your OpenAI API key in the sidebar.")
    elif not code_to_review.strip():
        st.warning("Please paste some code to review.")
    else:
        try:
            client = openai.OpenAI(api_key=api_key)
            
            with st.spinner("Analyzing code..."):
                system_prompt = """
                You are a senior software engineer and code reviewer. Your goal is to review code for readability, structure, and maintainability.
                Format your response clearly using Markdown.
                Include the following sections:
                1. 🔍 **Overall Summary** (A brief sentence about the code quality)
                2. 📏 **Readability** (Feedback on naming, comments, and clarity)
                3. 🏗️ **Structure & Design** (Feedback on logic flow, modularity, and patterns)
                4. 🛠️ **Maintainability** (Feedback on complexity, potential technical debt, and scalability)
                5. ✅ **Three Improvements** (Specific, actionable recommendations)
                6. 🌟 **One Positive Note** (Something the author did well)
                """
                
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": f"Review this code snippet:\n\n```python\n{code_to_review}\n```"}
                    ],
                    temperature=temperature
                )
                
                review_content = response.choices[0].message.content
                
                st.divider()
                st.markdown("## Review Result")
                st.markdown(review_content)
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")

# Footer
st.divider()
st.markdown("<div style='text-align: center; color: #666;'>Built for Assessment • Powered by OpenAI & Streamlit</div>", unsafe_allow_html=True)
