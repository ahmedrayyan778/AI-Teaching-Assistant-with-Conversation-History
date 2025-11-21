import streamlit as st
from google import genai
from google.genai import types
import io

# ================== CONFIG ==================
# 👉 Replace with your original Gemini API key
GEMINI_API_KEY = "AIzaSyA7H43UT8c8yU7pt3Sz40BzL4HIT8Xksno"

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt, temperature: float = 0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=config_params
        )
        return response.text
    except Exception as e:
        return f"⚠ Error: {e}"


# ================== UI ==================
st.set_page_config(page_title="AI Teaching Assistant", layout="centered")

# Inject custom CSS styling
st.markdown("""
<style>
body {background-color: #F3F6FA;}
.chat-container {
    background: #FFFFFF;
    border-radius: 10px;
    padding: 15px;
    max-height: 400px;
    overflow-y: auto;
    border: 1px solid #D4DAE3;
}
.user-msg {
    background: #DCF2FF;
    padding: 10px 15px;
    border-radius: 12px;
    margin-bottom: 8px;
    width: fit-content;
    max-width: 80%;
    font-size: 15px;
}
.bot-msg {
    background: #FFF7D1;
    padding: 10px 15px;
    border-radius: 12px;
    margin-bottom: 8px;
    width: fit-content;
    max-width: 80%;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖📚 AI Teaching Assistant")
st.write("Ask questions related to science, math, history, programming, or general knowledge!")

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Buttons
col1, col2 = st.columns(2)
with col1:
    if st.button("🗑 Clear Chat"):
        st.session_state.history = []
        st.rerun()

with col2:
    if st.session_state.history:
        export_data = ""
        for i, entry in enumerate(st.session_state.history, start=1):
            export_data += f"Q{i}: {entry['q']}\nA{i}: {entry['a']}\n\n"

        bio = io.BytesIO()
        bio.write(export_data.encode("utf-8"))
        bio.seek(0)

        st.download_button("⬇ Export Chat", data=bio, file_name="chat_history.txt", mime="text/plain")

# Input field
user_text = st.text_input("💬 Enter your question:")

if st.button("Ask"):
    if user_text.strip():
        with st.spinner("Thinking..."):
            reply = generate_response(user_text.strip())
            st.session_state.history.append({"q": user_text, "a": reply})
    else:
        st.warning("⚠ Please type something first.")

# Chat Display
st.markdown("### 📝 Conversation")
st.markdown("<div class='chat-container'>", unsafe_allow_html=True)

for chat in st.session_state.history:
    st.markdown(f"<div class='user-msg'><b>You:</b> {chat['q']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='bot-msg'><b>AI:</b> {chat['a']}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
#how to run and install the required packages
#pip install streamlit google-genai
#streamlit run app.py 