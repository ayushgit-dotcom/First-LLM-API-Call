# StudyBuddy AI – Gemini-Powered Study Assistant

An AI-powered study assistant built using Python and Google's Gemini API. StudyBuddy AI helps students understand concepts, generate quizzes, and retrieve answers from their personal study notes using Retrieval-Augmented Generation (RAG).

---

## Author & Developer

**Developed by:** Ayushman Raula

**Project Name:** StudyBuddy AI – Gemini-Powered Study Assistant

**Role:** AI Developer

**Internship:** Generative AI Internship at SkillMe

This project was designed and developed as part of the SkillMe Generative AI Internship, covering LLM integration, prompt engineering, Retrieval-Augmented Generation, Streamlit application development, guardrails, and evaluation.

---

## Project Overview

StudyBuddy AI is designed to make learning easier and more interactive. It uses Google's Gemini API to provide AI-powered responses and a RAG pipeline to answer questions based on personal study materials.

The project gradually evolved from a basic LLM API integration into a complete AI-powered study assistant with a web interface, document retrieval, safety guardrails, and an evaluation framework.

---

## Features

### 1. General Chat
- Interact with Google's Gemini AI.
- Ask questions and receive AI-generated responses.
- Maintain conversation history.

### 2. Explain Concept
- Get easy-to-understand explanations of difficult topics.
- Use structured explanations with examples.
- Understand concepts through simple language.

### 3. Generate Quiz
- Generate multiple-choice questions on selected topics.
- Specify the number of questions.
- Get answers and explanations.

### 4. Ask My Notes (RAG)
- Ask questions based on personal study notes.
- Retrieve relevant information using semantic search.
- Generate answers using retrieved context.
- Display source filenames, chunk IDs, and similarity scores.

### 5. Custom TXT File Upload
- Upload personal `.txt` study materials.
- Ask questions based on uploaded content.
- Retrieve relevant information from custom notes.

### 6. Guardrails
- Classify user requests as ALLOW, OFF_TOPIC, or UNSAFE.
- Handle unsupported or inappropriate requests.
- Use an uncertainty fallback when classification is unclear.

### 7. Evaluation Framework
- Evaluate retrieval and answer quality.
- Use a 12-question evaluation dataset.
- Calculate retrieval accuracy, answer pass rate, and keyword coverage.
- Save evaluation results in JSON format.

---

## Technologies Used

- **Programming Language:** Python 3.11
- **LLM:** Google Gemini API
- **SDK:** Google Gen AI SDK
- **Frontend:** Streamlit
- **RAG:** Retrieval-Augmented Generation
- **Embeddings:** Semantic embeddings
- **Similarity Measurement:** Cosine Similarity
- **Environment Management:** python-dotenv
- **Testing:** pytest
- **Version Control:** Git and GitHub

---

## Project Structure

```text
First-LLM-API-Call-Week3/
│
├── app.py
├── main.py
├── evaluate.py
├── eval_questions.json
├── evaluation_report.json
├── requirements.txt
│
├── conversation.py
├── prompts.py
├── templates.py
│
├── rag/
│   ├── pipeline.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retrieval.py
│   └── similarity.py
│
├── notes/
│   ├── ai_notes.txt
│   ├── python_notes.txt
│   └── sample_notes.txt
│
├── tests/
│   ├── test_chunking.py
│   └── test_similarity.py
│
└── README.md
```

---

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ayushgit-dotcom/First-LLM-API-Call.git
```

### Step 2: Navigate to the Project Directory

```bash
cd First-LLM-API-Call
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Gemini API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

---

## Running the Application

### Streamlit Web Application

Run:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

### Command-Line Application

You can also run the original command-line chatbot:

```bash
python main.py
```

Available commands include:

```text
/explain <topic>
/quiz <topic> <number>
/notes <question>
quit
```

---

## Evaluation

The project includes an evaluation framework using a dataset of 12 questions.

Run the evaluation:

```bash
python evaluate.py
```

The results are saved in:

```text
evaluation_report.json
```

### Latest Evaluation Results

| Metric | Result |
|---|---:|
| Total Questions | 12 |
| Passed | 12 |
| Failed | 0 |
| Retrieval Accuracy | 100% |
| Answer Pass Rate | 100% |
| Average Keyword Coverage | 100% |
| Overall Pass Rate | 100% |

**Note:** These results are based on the current 12-question evaluation dataset and do not represent guaranteed performance on all possible questions.

---

## Running Tests

Run the test suite using:

```bash
pytest -v
```

### Latest Test Results

```text
7 passed
```

All 7 existing tests passed successfully.

---

## Development Progress

| Week | Work Completed |
|---|---|
| Week 1 | Introduction to LLMs and first Gemini API integration |
| Week 2 | Prompt engineering and structured AI responses |
| Week 3 | Retrieval-Augmented Generation (RAG), embeddings, chunking, and semantic retrieval |
| Week 4 | Streamlit application, file upload, guardrails, and evaluation framework |

---

## Future Improvements

- Support PDF and DOCX document uploads.
- Add user authentication.
- Improve conversation memory.
- Add more advanced evaluation metrics.
- Improve retrieval accuracy with better embedding and ranking techniques.
- Deploy the application online.

---

## Internship Information

**Program:** Generative AI Internship

**Organization:** SkillMe

**Project:** StudyBuddy AI – Gemini-Powered Study Assistant

**Development:** Weeks 1–4

---

## Author

**Ayushman Raula**

AI Developer | B.Tech Computer Science Engineering (AI & ML)

GitHub: [ayushgit-dotcom](https://github.com/ayushgit-dotcom)

---

*© 2026 Ayushman Raula. Developed as part of the SkillMe Generative AI Internship.*