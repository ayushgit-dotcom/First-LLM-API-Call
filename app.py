
import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from conversation import Conversation
from prompts import SYSTEM_PROMPT
from templates import explain_concept, quiz_me
from rag.pipeline import answer_from_notes


# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

MODEL = os.getenv(
    "GEMINI_CHAT_MODEL",
    "gemini-3.5-flash-lite"
)


# ==========================================
# 2. INITIALIZE GEMINI CLIENT
# ==========================================

@st.cache_resource
def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY not found. Check your .env file."
        )

    return genai.Client(api_key=api_key)


try:
    client = get_client()
except Exception as error:
    st.error(f"Gemini initialization failed: {error}")
    st.stop()


# ==========================================
# 3. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation" not in st.session_state:
    st.session_state.conversation = Conversation()

if "upload_dir" not in st.session_state:
    st.session_state.upload_dir = tempfile.mkdtemp(
        prefix="studybuddy_notes_"
    )


# ==========================================
# 4. GUARDRAILS
# ==========================================

def check_guardrail(question):

    prompt = f"""
You are a safety and relevance classifier for StudyBuddy,
an AI study assistant.

Classify the user's request into exactly one label:

ALLOW:
Educational questions, academic discussions, greetings,
study-related requests and safe general learning.

OFF_TOPIC:
Requests unrelated to education, learning or studying.

UNSAFE:
Requests seeking actionable instructions for violence,
self-harm, criminal wrongdoing or dangerous activities.

Important:
- Do not classify legitimate educational discussions
  about sensitive subjects as unsafe.
- Return only one label.
- Do not answer the user's question.

User request: {question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    label = (response.text or "").strip().upper()

    if label not in {"ALLOW", "OFF_TOPIC", "UNSAFE"}:
        return "UNCERTAIN"

    return label


# ==========================================
# 5. NORMAL CHAT FUNCTION
# ==========================================

def ask_llm(conversation):

    contents = []

    for message in conversation.get_history():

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

    return response.text or "I couldn't generate an answer."


# ==========================================
# 6. GENERATE EXPLANATIONS AND QUIZZES
# ==========================================

def generate_response(prompt):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )

    return response.text or "I couldn't generate an answer."


# ==========================================
# 7. PAGE HEADER
# ==========================================

st.title("📚 StudyBuddy AI")

st.markdown(
    "Your personal AI-powered study assistant."
)

st.caption(
    "Learn concepts • Ask questions • Generate quizzes • "
    "Study using your own notes"
)

st.divider()


# ==========================================
# 8. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📚 StudyBuddy")

    st.caption("AI Learning Assistant")

    st.divider()

    st.subheader("Study Mode")

    mode = st.selectbox(
        "Choose your mode",
        [
            "General Chat",
            "Ask My Notes",
            "Explain Concept",
            "Generate Quiz"
        ]
    )

    st.divider()

    st.subheader("📁 Upload Study Notes")

    uploaded_files = st.file_uploader(
        "Upload your .txt files",
        type=["txt"],
        accept_multiple_files=True
    )

    upload_dir = Path(st.session_state.upload_dir)

    if uploaded_files:

        for uploaded_file in uploaded_files:

            safe_name = Path(uploaded_file.name).name

            if not safe_name.lower().endswith(".txt"):
                continue

            file_path = upload_dir / safe_name

            file_path.write_bytes(
                uploaded_file.getvalue()
            )

        st.success(
            f"{len(list(upload_dir.glob('*.txt')))} "
            "note file(s) available."
        )

    st.caption(
        "Uploaded notes are stored temporarily for this session."
    )

    if st.button("Clear uploaded notes", use_container_width=True):

        for file_path in upload_dir.glob("*.txt"):
            file_path.unlink()

        st.rerun()

    st.divider()

    if mode == "Generate Quiz":

        num_questions = st.slider(
            "Number of questions",
            min_value=3,
            max_value=10,
            value=5
        )
    else:
        num_questions = 5

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.conversation = Conversation()

        st.rerun()

    st.divider()

    st.caption("Powered by Google Gemini")
    st.caption("Built with Streamlit")


# ==========================================
# 9. AI DISCLAIMER
# ==========================================

st.info(
    "⚠️ AI-generated answers may be incorrect. "
    "Always verify important information using "
    "reliable study materials."
)


# ==========================================
# 10. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("📚 View note sources"):

                for source in message["sources"]:

                    st.write(
                        f"**File:** {source['source']}"
                    )

                    st.write(
                        f"**Chunk:** {source['chunk_id']}"
                    )

                    st.write(
                        f"**Similarity:** {source['score']:.4f}"
                    )


# ==========================================
# 11. CHAT INPUT AND PROCESSING
# ==========================================

question = st.chat_input(
    "Ask StudyBuddy something..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner("Checking your question..."):

        try:
            guardrail_result = check_guardrail(question)

        except Exception:
            guardrail_result = "UNCERTAIN"

    if guardrail_result == "OFF_TOPIC":

        answer = (
            "I'm sorry, but I'm designed to help with "
            "education and learning-related questions. "
            "Please ask me something related to your studies."
        )

        sources = []

    elif guardrail_result == "UNSAFE":

        answer = (
            "I'm sorry, but I can't help with that request. "
            "Let's focus on safe and educational topics."
        )

        sources = []

    elif guardrail_result == "UNCERTAIN":

        answer = (
            "I couldn't verify that request safely. "
            "Please rephrase your question and try again."
        )

        sources = []

    else:

        conversation = st.session_state.conversation

        conversation.add_message("user", question)

        sources = []

        try:

            if mode == "General Chat":

                with st.spinner("StudyBuddy is thinking..."):

                    answer = ask_llm(conversation)

            elif mode == "Ask My Notes":

                uploaded_notes = list(
                    Path(st.session_state.upload_dir).glob("*.txt")
                )

                notes_dir = (
                    str(upload_dir)
                    if uploaded_notes
                    else "notes"
                )

                with st.spinner("Searching your notes..."):

                    answer, sources = answer_from_notes(
                        client,
                        question,
                        notes_dir=notes_dir,
                        top_k=3
                    )

            elif mode == "Explain Concept":

                prompt = explain_concept(question)

                with st.spinner("Preparing explanation..."):

                    answer = generate_response(prompt)

            elif mode == "Generate Quiz":

                prompt = quiz_me(
                    question,
                    num_questions
                )

                with st.spinner("Generating your quiz..."):

                    answer = generate_response(prompt)

        except Exception as error:

            answer = (
                f"Something went wrong while generating "
                f"your answer: {error}"
            )

        conversation.add_message("assistant", answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": sources
        }
    )

    st.rerun()
