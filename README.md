# 🤖 AI Chatbot – Your First LLM API Call

A beginner-friendly terminal-based AI chatbot built using Python and Google's Gemini API. This project demonstrates how to integrate a Large Language Model (LLM) into a Python application and create an interactive chatbot with conversation memory.

## ✨ Features

- **Gemini API Integration:** Communicates with Google's Gemini AI model.
- **Interactive Chat:** Ask questions and receive AI-generated responses directly in the terminal.
- **Conversation Memory:** Understands follow-up questions using previous messages in the current session.
- **Secure API Key Management:** Stores API credentials in a `.env` file.
- **Error Handling:** Handles API errors without immediately terminating the chatbot.
- **Exit Command:** Type `quit` to end the conversation.
- **Beginner-Friendly:** Simple Python code with a reusable `ask_llm()` function.

## 🛠️ Technologies Used

- Python 3.12
- Google Gemini API
- Google Gen AI Python SDK (`google-genai`)
- Python-dotenv

## 📁 Project Structure

```text
First-LLM-API-Call/
│
├── .venv/              # Virtual environment
├── main.py             # Main chatbot application
├── test_api.py         # Initial API connection test
├── requirements.txt    # Project dependencies
├── .env                # Gemini API key (private)
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd First-LLM-API-Call
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project directory and add:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/).

### 6. Run the chatbot

```bash
python main.py
```

## 💬 Example Interaction

```text
================================
          AI CHATBOT
================================
Ask me anything!
Type 'quit' to exit.
--------------------------------

You: What is Generative AI?

Bot: Generative AI is a type of artificial intelligence
that creates new content such as text, images, audio and code.

You: What are its advantages?

Bot: Generative AI offers advantages such as increased
productivity, creativity, automation and personalization.

You: quit

Bot: Goodbye! Have a great day!
```

## 🧠 How It Works

1. The application loads the Gemini API key from the `.env` file.
2. The Gemini client establishes a connection to the API.
3. A chat session is created to maintain conversation history.
4. The user enters a question in the terminal.
5. The `ask_llm()` function sends the message to Gemini.
6. Gemini generates a response using the conversation context.
7. The chatbot displays the response and waits for the next message.

## 🔐 Security

- Never upload your `.env` file to GitHub.
- Keep your Gemini API key private.
- The `.gitignore` file excludes sensitive files and the virtual environment.

## 🚀 Future Improvements

- Add a graphical user interface (GUI).
- Add support for different AI models.
- Implement conversation export.
- Add customizable chatbot personalities.
- Improve error handling and response formatting.

## 🎯 Learning Outcomes

Through this project, I learned:

- How to work with Large Language Model APIs.
- How to integrate Gemini into Python applications.
- How to manage API keys using environment variables.
- How to create reusable Python functions.
- How to maintain conversation history.
- How to handle API errors.
- How to build an interactive terminal-based chatbot.

## 🙌 Acknowledgement

This project was developed as part of my **Generative AI Internship at SkillMe**, with the goal of gaining practical experience in working with LLM APIs and Python-based AI applications.

---

**Built with Python and Google Gemini API.** ❤️