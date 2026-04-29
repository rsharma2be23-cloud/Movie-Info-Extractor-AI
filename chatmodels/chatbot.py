import os
import sys
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage# to make 3 objects

# Load API keys from .env file
load_dotenv()

# Initialize Groq LLM (chat model)
model = init_chat_model(
    model="llama-3.3-70b-versatile", 
    model_provider="groq",
    temperature=0  # 0 = logical, 1 = creative
)
print("choose your Ai mode")
print("press 1 for angry")
print("press 2 for funny")
print("press 3 for sad")

choice=int(input("Tell your response:-"))
if choice==1:
    mode="you are a angry and impatient ai"
elif choice==2:
    mode="you are a funny and hilarious ai"
elif choice==3:
    mode="you are sad and in depression"



# This list will store full conversation (memory)
messages = [
    SystemMessage(content=mode)# initialized brforehand as remains same throughout conversation
    
]

print("--- STARTING REQUEST ---")
print("Type 0 to exit the conversation")

while True:

    # Take user input
    prompt = input("You: ")

    # Exit condition
    if prompt == "0":
        break

    # Add user message to history
    messages.append(HumanMessage(content=prompt))# prompt is a HumanMessage

    # Send full conversation history to model
    response = model.invoke(messages)

    # Add AI response to history
    messages.append(AIMessage(content=response.content))

    # Print AI response
    print("Robot:", response.content)

print("\n--- FULL CHAT HISTORY ---")

for msg in messages:
    print(msg)