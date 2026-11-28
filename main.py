
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_PROMPT
from conversation import Conversation
from templates import explain_concept, quiz_me
from rag.pipeline import answer_from_notes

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

MODEL = os.getenv("GEMINI_CHAT_MODEL", "gemini-3.5-flash-lite")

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

        for message in history:

            if message["role"] == "system":
                continue

            role = message["role"]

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
print("  /notes <question>      - Search your study notes")
print("  quit                   - Exit chatbot")

print("--------------------------------\n")

# ==========================================
# 6. CONTINUOUS CONVERSATION LOOP
# ==========================================

while True:

    try:

        user_input = input("You: ").strip()

        if user_input.lower() == "quit":

            print("\nStudyBuddy: Goodbye! Happy learning!")
            break

        if not user_input:
            continue

        # ==================================
        # 7. HANDLE /NOTES COMMAND (WEEK 3)
        # ==================================

        if user_input.startswith("/notes"):

            parts = user_input.split(maxsplit=1)

            if len(parts) != 2 or not parts[1].strip():

                print("Usage: /notes <question>\n")
                continue

            question = parts[1].strip()

            try:

                answer, sources = answer_from_notes(
                    client,
                    question
                )

                print("\nStudyBuddy:", answer)

                print("\nSources used:")

                for source in sources:

                    print(
                        f"- {source['source']} "
                        f"(chunk {source['chunk_id']}, "
                        f"score {source['score']:.3f})"
                    )

                print()

            except Exception as error:

                print(f"\nStudyBuddy: Notes search failed: {error}\n")

            continue

        # ==================================
        # 8. HANDLE /EXPLAIN COMMAND
        # ==================================

        if user_input.startswith("/explain"):

            parts = user_input.split(maxsplit=1)

            if len(parts) != 2 or not parts[1].strip():

                print("Usage: /explain <topic>\n")
                continue

            topic = parts[1].strip()

            prompt = explain_concept(topic)

        # ==================================
        # 9. HANDLE /QUIZ COMMAND
        # ==================================

        elif user_input.startswith("/quiz"):

            parts = user_input.split()

            if len(parts) < 3:

                print("Usage: /quiz <topic> <number>\n")
                continue

            try:

                num_questions = int(parts[-1])

                if num_questions <= 0:
                    raise ValueError

            except ValueError:

                print("Please enter a valid positive number.\n")
                continue

            topic = " ".join(parts[1:-1])

            if not topic:

                print("Please enter a quiz topic.\n")
                continue

            prompt = quiz_me(topic, num_questions)

        # ==================================
        # 10. NORMAL CONVERSATION
        # ==================================

        else:

            prompt = user_input

        # ==================================
        # 11. STORE USER MESSAGE
        # ==================================

        conversation.add_message("user", prompt)

        # ==================================
        # 12. GET AI RESPONSE
        # ==================================

        answer = ask_llm(conversation)

        # ==================================
        # 13. DISPLAY AI RESPONSE
        # ==================================

        if answer:

            conversation.add_message("assistant", answer)

            print("\nStudyBuddy:", answer)
            print()

        else:

            conversation.messages.pop()

            print("Please try again.\n")

    except KeyboardInterrupt:

        print("\n\nStudyBuddy: Chat interrupted. Goodbye!")
        break
