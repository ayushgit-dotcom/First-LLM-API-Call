
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Please check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Create a chat session with conversation memory
chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)


# Function to communicate with Gemini
def ask_llm(prompt):
    try:
        response = chat.send_message(prompt)

        return response.text or "No response generated."

    except Exception as error:
        return f"Something went wrong: {error}"


# Main chatbot interface
print("================================")
print("          AI CHATBOT")
print("================================")
print("Ask me anything!")
print("Type 'quit' to exit.")
print("--------------------------------\n")


# Continuous conversation loop
while True:
    try:
        user_input = input("You: ").strip()

        # Exit condition
        if user_input.lower() == "quit":
            print("\nBot: Goodbye! Have a great day!")
            break

        # Ignore empty input
        if not user_input:
            continue

        # Get AI response
        answer = ask_llm(user_input)

        print("\nBot:", answer)
        print()

    except KeyboardInterrupt:
        print("\n\nBot: Chat interrupted. Goodbye!")
        break
