# StudyBuddy AI – Gemini-Powered Study Assistant

StudyBuddy AI is a Python-based conversational AI study assistant powered by Google's Gemini API. It helps students understand concepts, generate quizzes, and interact through context-aware conversations.

## Features

- **AI Chatbot:** Ask questions and receive AI-generated responses.
- **Conversation Memory:** Maintains the latest 10 user and assistant messages.
- **System Prompt:** Uses reusable instructions to define the assistant's behaviour.
- **Concept Explanation:** Explain any topic using the `/explain` command.
- **Quiz Generation:** Generate multiple-choice quizzes using `/quiz`.
- **Context Management:** Automatically removes older messages while preserving the system prompt.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- Git and GitHub

## Project Structure

```text
First-LLM-API-Call/
│
├── main.py
├── prompts.py
├── conversation.py
├── templates.py
│
├── test_context.py
├── test_conversation.py
├── test_templates.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ayushgit-dotcom/First-LLM-API-Call.git
```

### 2. Open the project directory

```bash
cd First-LLM-API-Call
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your `.env` file to GitHub.

### 6. Run StudyBuddy

```bash
python main.py
```

## Available Commands

| Command | Description |
|---|---|
| `/explain Python` | Explains Python |
| `/quiz Python 5` | Generates 5 Python questions |
| `/quiz Data Structures 5` | Generates 5 Data Structures questions |
| `quit` | Exits the chatbot |

## Running Tests

```bash
python test_conversation.py
python test_templates.py
python test_context.py
```

## Learning Outcomes

Through this project, I explored:

- Integrating an LLM using an API.
- Writing reusable system prompts.
- Managing conversation history using Python classes.
- Building reusable prompt templates.
- Implementing chatbot commands.
- Managing context length in AI applications.

## Internship Project

Developed as part of the **Generative AI Virtual Internship at SkillMe – Week 2**.

---

**Author:** Ayushman Raula

[GitHub Profile](https://github.com/ayushgit-dotcom)