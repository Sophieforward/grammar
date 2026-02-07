import streamlit as st
import google.generativeai as genai

# Page configuration
st.set_page_config(
    page_title="English Grammar Helper",
    page_icon="📝",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar for API Key
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    st.markdown("---")
    st.markdown("""
        **How to use:**
        1. Enter your Gemini API key.
        2. Type an English sentence in the chat box.
        3. The AI will correct your grammar and explain the rules.
    """)

# Main Content
st.title("📝 English Grammar Helper")
st.subheader("Powered by Gemini 1.5 Flash")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Enter a sentence to check..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Check for API Key
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar to proceed.")
    else:
        try:
            # Configure Gemini API
            genai.configure(api_key=api_key)
            
            # Initialize model
            # Using custom model name as requested: gemini-3-flash-preview
            model = genai.GenerativeModel('gemini-3-flash-preview') 

            # Create prompt for grammar correction
            system_instruction = f"""
            You are a helpful English grammar tutor.
            The user will provide a sentence. 
            Your task is to:
            1. Correct any grammatical errors in the sentence.
            2. Explain the grammar rules that were violated, if any.
            3. Provide the corrected sentence clearly.
            4. If the sentence is correct, praise the user and explain why it is correct.
            
            User Sentence: {prompt}
            """

            # Generate response
            with st.spinner("Analyzing grammar..."):
                response = model.generate_content(system_instruction)
                response_text = response.text

            # Display assistant response
            with st.chat_message("assistant"):
                st.markdown(response_text)
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response_text})

        except Exception as e:
            st.error(f"An error occurred: {e}")
