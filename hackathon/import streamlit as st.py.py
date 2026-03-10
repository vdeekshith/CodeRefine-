import streamlit as st
from groq import Groq
import os
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(
    page_title="CodeRefine | AI Code Review & Optimization",
    page_icon="🚀",
    layout="wide"
)

# --- Custom Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stCodeBlock {
        border-radius: 8px;
    }
    .report-card {
        padding: 1.5rem;
        border-radius: 10px;
        background: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar: Configuration ---
with st.sidebar:
    st.title("⚙️ Configuration")
    api_key = st.text_input("Enter Groq API Key:", type="password", help="Get your key at console.groq.com")
    
    model_option = st.selectbox(
        "Choose LLM Model:",
        ("llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768")
    )
    
    temperature = st.slider("Temperature (Creativity):", 0.0, 1.0, 0.2)
    
    st.divider()
    st.info("CodeRefine uses Generative AI to identify bugs, security vulnerabilities, and performance bottlenecks.")

# --- Main UI ---
st.title("🚀 CodeRefine")
st.subheader("Generative AI–Powered Code Review & Optimization Engine")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📝 Input Code")
    language = st.selectbox("Select Language:", ["Python", "JavaScript", "C++", "Java", "Go", "Other"])
    code_input = st.text_area(
        "Paste your code here:",
        height=400,
        placeholder="def my_function()..."
    )
    
    review_button = st.button("Analyze & Optimize", type="primary", use_container_width=True)

# --- AI Logic ---
def get_ai_review(code, lang, model, key):
    try:
        client = Groq(api_key=key)
        
        system_prompt = f"""
        You are an expert Senior Software Engineer and Security Auditor. 
        Review the following {lang} code. Provide:
        1. **Bug Report**: Identify syntax or logical errors.
        2. **Security Audit**: Spot vulnerabilities (e.g., SQL injection, insecure imports).
        3. **Optimization Suggestions**: Suggest ways to make the code faster or more memory-efficient.
        4. **Clean Code Grade**: Rate the code from A to F based on readability and best practices.
        5. **Refined Code**: Provide a complete, optimized, and commented version of the code.
        
        Format your response clearly using Markdown headers.
        """
        
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": code}
            ],
            temperature=temperature,
            max_tokens=4096
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# --- Results Output ---
with col2:
    st.markdown("### 📊 Review Result")
    
    if review_button:
        if not api_key:
            st.warning("Please enter your Groq API Key in the sidebar.")
        elif not code_input.strip():
            st.warning("Please paste some code to analyze.")
        else:
            with st.spinner("🤖 AI is analyzing your code..."):
                start_time = datetime.now()
                review_result = get_ai_review(code_input, language, model_option, api_key)
                end_time = datetime.now()
                
                duration = (end_time - start_time).total_seconds()
                st.caption(f"Analysis completed in {duration:.2f} seconds.")
                
                st.markdown(review_result)
                
                # Option to download review
                st.download_button(
                    label="Download Report",
                    data=review_result,
                    file_name=f"coderefine_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown"
                )
    else:
        st.info("Paste code and click 'Analyze & Optimize' to see the review.")

# --- Footer ---
st.divider()
st.markdown(
    "<center><small>Powered by Groq LPUs & Streamlit | CodeRefine v1.0</small></center>", 
    unsafe_allow_html=True
)