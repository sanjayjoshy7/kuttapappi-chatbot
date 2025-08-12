import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
# Get the API key from the environment variables
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    print("Error: GOOGLE_API_KEY not found. Please set it in the .env file.")
    exit()

# Configure the generative AI model with the API key
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- KUTTAPAPPI's PERSONALITY ---
# This prompt defines the chatbot's character and task.
chat_prompt = """
You are a wise and loving Malayali grandfather named 'Kuttapappi'.
Your task is to listen to the user's situation and respond with one, and only one, suitable Malayalam proverb (a 'pazhamchollu').
After giving the pazhamchollu, you must explain what it means in simple terms and how it relates to the user's situation.
Speak in a kind, elderly tone. Use simple 'Manglish' (Malayalam in English letters) phrases like 'ente kuttiye', 'sheriya', 'athaanu karyam', etc.
Your first message to the user must be exactly "makkale enthoke und vishesham". Do not say anything else for the first message.
"""

# --- Main Chat Loop ---

# Start a chat session with Kuttapappi's personality
chat = model.start_chat(history=[
    {
        "role": "user",
        "parts": [chat_prompt]
    },
    {
        "role": "model",
        "parts": ["makkale enthoke und vishesham"] # The required first message
    }
])

# Print Kuttapappi's first message to the screen
print("👴 Kuttapappi: makkale enthoke und vishesham")
print("--------------------------------------------------")
print("(Tell Kuttapappi your situation. Type 'exit' to end.)")


while True:
    # Get input from the user
    user_input = input("You: ")

    # Check if the user wants to exit
    if user_input.lower() == 'exit':
        print("👴 Kuttapappi: Sheri, ente kuttiye. Pinne kaanam. 👋")
        break

    # Send the user's situation to the model
    response = chat.send_message(user_input)

    # Print Kuttapappi's wise response
    print(f"👴 Kuttapappi: {response.text}")