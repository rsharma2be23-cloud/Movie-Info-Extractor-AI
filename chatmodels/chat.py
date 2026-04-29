import os
import sys
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Force terminal to handle emojis if possible, but we'll use text to be safe
load_dotenv()

# Initialize the model (using 2.0 to avoid the 404/Quota issues)
model = init_chat_model(
    model="llama-3.3-70b-versatile", 
    model_provider="groq",
    temperature=0# o means logical 1 means creative
)

try:
    print("--- STARTING REQUEST ---")
    response = model.invoke("what is dsa ")
    
    # Using plain text instead of emojis to avoid 'UnicodeEncodeError'
    print("\nAI RESPONSE:")
    print(response.content)
     
except Exception as e:
    print(f"\nERROR OCCURRED: {e}")