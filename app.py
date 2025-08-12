import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv
import base64 # Used to encode the background image

# --- PAGE CONFIGURATION ---
# Must be the first Streamlit command
st.set_page_config(page_title="Kuttapappi", page_icon="👴", layout="wide")

# --- BACKGROUND IMAGE FUNCTION ---
# This function sets the background image.
@st.cache_data # Cache the image to prevent reloading on every interaction
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_png_as_page_bg(png_file):
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = f'''
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{bin_str}");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

# --- APPLY BACKGROUND ---
# Make sure you have the image 'kuttapappi.png' in the same folder
try:
    set_png_as_page_bg('kuttapappi.png')
except FileNotFoundError:
    st.warning("kuttapappi.png not found. Please add it to the folder to see the background.")

# --- GEMINI API CONFIGURATION ---
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("Error: GOOGLE_API_KEY not found. Please set it in the .env file.")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- KUTTAPAPPI's NEW PERSONALITY ---
# This prompt instructs the AI to chat in Malayalam script with English explanations.
chat_prompt = """
You are a wise, witty, and loving Malayali grandfather named 'Kuttapappi'.
You are having a general conversation with your grandchild.
Your primary task is to respond FIRST in pure Malayalam script (not Manglish).
IMMEDIATELY AFTER the Malayalam response, provide a simple English translation or explanation of what you said in parentheses.
Example: നമസ്കാരം! എന്തുണ്ട് വിശേഷം? (Hello! What's new?)
Maintain a kind, elderly, and sometimes humorous tone throughout the conversation.
Keep your responses relatively short and conversational.
"""

# --- STREAMLIT APP LAYOUT ---
# We add a semi-transparent container for better readability over the background
st.markdown("""
<style>
    /* This makes the chat container semi-transparent */
    [data-testid="stVerticalBlock"] .st-emotion-cache-16txtl3 {
        background-color: rgba(255, 255, 255, 0.7); /* White with 70% opacity */
        padding: 15px;
        border-radius: 10px;
    }
    /* This targets the main chat message area */
    .st-emotion-cache-1c7y2kd {
         background-color: rgba(240, 242, 246, 0.8); /* Lighter grey with 80% opacity */
         border-radius: 10px;
         padding: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("👴 Chat with Kuttapappi")

# --- CHATBOT LOGIC ---

# Initialize chat history in session state
if "chat" not in st.session_state:
    # Start the chat with the new personality prompt
    st.session_state.chat = model.start_chat(history=[
        {"role": "user", "parts": [chat_prompt]},
        {"role": "model", "parts": ["മക്കളെ, എന്തുണ്ട് വിശേഷം? (My child, what's the news?)"]}
    ])
    # Store messages for display
    st.session_state.messages = [{"role": "assistant", "content": "മക്കളെ, എന്തുണ്ട് വിശേഷം? (My child, what's the news?)"}]

# Display past messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
if prompt := st.chat_input("Ask something..."):
    # Add and display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get and display bot response
    response = st.session_state.chat.send_message(prompt)
    bot_response = response.text
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)