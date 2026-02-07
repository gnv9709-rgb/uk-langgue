import streamlit as st
import google.generativeai as genai

# Page Configuration
st.set_page_config(
    page_title="AI English Grammar Coach",
    page_icon="🇬🇧",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .stTextArea textarea {
        font-size: 16px;
    }
    .stSuccess {
        background-color: #d4edda;
        color: #155724;
        padding: 10px;
        border-radius: 5px;
    }
    .stInfo {
        background-color: #e2e3e5;
        color: #383d41;
        padding: 10px;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Application Title
    st.title("🇬🇧 AI English Grammar Coach")
    st.markdown("Improve your English grammar instantly with the power of Gemini AI.")

    # Sidebar: API Key Configuration
    with st.sidebar:
        st.header("🔑 API Configuration")
        st.markdown(
            "To use this app, you need a Google Gemini API Key. "
            "[Get your key here](https://aistudio.google.com/app/apikey)."
        )
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Paste your API key here (starts with AIza...)",
            help="Your API key is used locally and not stored."
        )

        if not api_key:
            st.warning("⚠️ Please enter your API key to proceed.")
            st.stop()
        
        # Configure the Gemini API
        try:
            genai.configure(api_key=api_key)
            st.success("✅ API Key configured!")
        except Exception as e:
            st.error(f"❌ Invalid API Key: {e}")
            st.stop()

    # Main Input Area
    st.subheader("📝 Your Sentence")
    user_input = st.text_area(
        "Enter English text to check logic and grammar:",
        height=150,
        placeholder="e.g., She don't like apples because it is sour."
    )

    if st.button("✨ Check Grammar", type="primary"):
        if not user_input.strip():
            st.warning("Please enter some text to check.")
            return

        with st.spinner("Analyzing your text..."):
            try:
                # Initialize Model
                model = genai.GenerativeModel('gemini-3-flash-preview')

                # System Prompt construction
                prompt = f"""
                Act as an expert English grammar tutor. Analyze the following text:
                
                "{user_input}"

                Please provide the response in the following format:
                1. **Corrected Text**: The grammatically correct version of the text.
                2. **Explanation**: A bulleted list explaining each grammatical error found (in Korean) and why the correction was made.
                3. **Better Alternative**: A more natural or native-sounding way to rephrase the sentence (optional).
                
                Keep the tone encouraging and educational.
                """

                # Generate Response
                response = model.generate_content(prompt)
                
                # Display Results
                st.markdown("### 🎯 Result")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
