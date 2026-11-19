
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_PROMPT
from conversation import Conversation
from templates import explain_concept, quiz_me


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "API key not found. Please check your .env file."
    )


# ==========================================
# 2. INITIALIZE GEMINI CLIENT
# ==========================================

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# ==========================================
# 3. CREATE CONVERSATION OBJECT
# ==========================================

conversation = Conversation()


# ==========================================
# 4. FUNCTION TO COMMUNICATE WITH GEMINI
# ==========================================

def ask_llm(conversation):

    try:
        contents = []

        history = conversation.get_history()

        # Convert conversation history
        # into Gemini-compatible format

        for message in history:

            if message["role"] == "system":
                continue

            role = message["role"]

            # Gemini uses "model" instead of "assistant"
            if role == "assistant":
                role = "model"

            contents.append(
                types.Content(
                    role=role,
                    parts=[
                        types.Part.from_text(
                            text=message["content"]
                        )
                    ]
                )
            )

        # Send conversation history to Gemini
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT
            )
        )

        return response.text

    except Exception as error:

        print(f"\nAPI Error: {error}")
        return None


# ==========================================
# 5. MAIN CHATBOT INTERFACE
# ==========================================

print("================================")
print("          STUDYBUDDY AI")
print("================================")

print("Ask me anything!")
print("\nAvailable Commands:")
print("  /explain <topic>       - Explain a concept")
print("  /quiz <topic> <number> - Generate a quiz")
print("  quit                   - Exit chatbot")

print("--------------------------------\n")


# ==========================================
# 6. CONTINUOUS CONVERSATION LOOP
# ==========================================

while True:

    try:

        user_input = input("You: ").strip()

        # Exit condition
        if user_input.lower() == "quit":

            print("\nStudyBuddy: Goodbye! Happy learning!")
            break

        # Ignore empty input
        if not user_input:
            continue


        # ==================================
        # 7. HANDLE /EXPLAIN COMMAND
        # ==================================

        if user_input.startswith("/explain"):

            parts = user_input.split(maxsplit=1)

            if len(parts) != 2 or not parts[1].strip():

                print("Usage: /explain <topic>\n")
                continue

            topic = parts[1].strip()

            prompt = explain_concept(topic)


        # ==================================
        # 8. HANDLE /QUIZ COMMAND
        # ==================================

        elif user_input.startswith("/quiz"):

            parts = user_input.split()

            if len(parts) < 3:

                print("Usage: /quiz <topic> <number>\n")
                continue

            try:

                # Extract number from last position
                num_questions = int(parts[-1])

                if num_questions <= 0:
                    raise ValueError

            except ValueError:

                print("Please enter a valid positive number.\n")
                continue

            # Extract complete topic
            topic = " ".join(parts[1:-1])

            if not topic:

                print("Please enter a quiz topic.\n")
                continue

            prompt = quiz_me(topic, num_questions)


        # ==================================
        # 9. HANDLE NORMAL CONVERSATION
        # ==================================

        else:

            prompt = user_input


        # ==================================
        # 10. STORE USER MESSAGE
        # ==================================

        conversation.add_message("user", prompt)


        # ==================================
        # 11. GET AI RESPONSE
        # ==================================

        answer = ask_llm(conversation)


        # ==================================
        # 12. STORE AND DISPLAY AI RESPONSE
        # ==================================

        if answer:

            conversation.add_message("assistant", answer)

            print("\nStudyBuddy:", answer)
            print()

        else:

            # Remove failed user message
            conversation.messages.pop()

            print("Please try again.\n")


    except KeyboardInterrupt:

        print("\n\nStudyBuddy: Chat interrupted. Goodbye!")
        break
