# StudyBuddy AI – Gemini-Powered Study Assistant

StudyBuddy AI is a Python-based conversational AI study assistant powered by Google's Gemini API. It helps students understand concepts, generate quizzes, interact through context-aware conversations, and retrieve answers from personal study notes using Retrieval-Augmented Generation (RAG).

## Features

### Week 1 – Gemini API Integration
- Integrated Google's Gemini API using the Google Gen AI SDK.
- Generated AI responses from user prompts.

### Week 2 – Conversational Study Assistant
- **AI Chatbot:** Ask questions and receive AI-generated responses.
- **Conversation Memory:** Maintains the latest 10 user and assistant messages.
- **System Prompt:** Uses reusable instructions to define the assistant's behaviour.
- **Concept Explanation:** Explain topics using `/explain`.
- **Quiz Generation:** Generate multiple-choice quizzes using `/quiz`.
- **Context Management:** Removes older messages while preserving the system prompt.

### Week 3 – Retrieval-Augmented Generation (RAG)
- **Text Chunking:** Splits study notes into smaller chunks with overlapping content.
- **Embeddings:** Generates vector embeddings using Gemini's embedding model.
- **Semantic Retrieval:** Uses cosine similarity to find relevant note chunks.
- **Top-3 Retrieval:** Selects the three most relevant chunks for a question.
- **Embedding Cache:** Stores generated embeddings in a local JSON cache to reduce repeated API calls.
- **Source References:** Displays the source filenames and retrieved chunk information.
- **Grounded Answers:** Generates answers using retrieved study-note context.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- pytest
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
├── rag/
│   ├── __init__.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── similarity.py
│   ├── retrieval.py
│   └── pipeline.py
│
├── notes/
│   ├── python_notes.txt
│   ├── ai_notes.txt
│   └── sample_notes.txt
│
├── tests/
│   ├── test_chunking.py
│   └── test_similarity.py
│
├── test_context.py
├── test_conversation.py
├── test_templates.py
├── test_api.py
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
| `/quiz Python 5` | Generates 5 Python quiz questions |
| `/quiz Data Structures 5` | Generates 5 Data Structures quiz questions |
| `/notes What is machine learning?` | Retrieves relevant study notes and generates an answer |
| `quit` | Exits the chatbot |

## RAG Workflow

1. Load study notes from the `notes/` directory.
2. Split the text into chunks with overlap.
3. Generate embeddings for document chunks.
4. Convert the user's question into a query embedding.
5. Calculate cosine similarity between the query and document embeddings.
6. Retrieve the top 3 relevant chunks.
7. Generate an answer using the retrieved context.
8. Display the answer along with source information.

## Running Tests

Run the Week 3 tests:

```bash
python -m pytest tests/ -q
```

Run all pytest-discovered tests:

```bash
python -m pytest -q
```

## Learning Outcomes

Through this project, I explored:

- Integrating an LLM using an API.
- Writing reusable system prompts.
- Managing conversation history using Python classes.
- Building reusable prompt templates.
- Implementing chatbot commands.
- Managing context length in AI applications.
- Understanding text chunking and vector embeddings.
- Implementing semantic search using cosine similarity.
- Building a basic RAG pipeline.
- Caching embeddings to reduce repeated API calls.

## Internship Project

Developed as part of the **Generative AI Virtual Internship at SkillMe – Weeks 1, 2 and 3**.

---

**Author:** Ayushman Raula

[GitHub Profile](https://github.com/ayushgit-dotcom)