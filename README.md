# Semantic Cache for LLM Applications

## Overview

Semantic Cache is a Python-based project designed to reduce redundant Large Language Model (LLM) API calls by storing and retrieving responses based on semantic similarity.

Instead of relying on exact text matching, the application generates sentence embeddings and uses FAISS to identify semantically similar questions. If a matching response is found, it is retrieved from the cache. Otherwise, a new response is generated using the Gemini API and stored in an SQLite database.

## Features

- **Semantic Search:** Identifies similar questions using sentence embeddings.
- **FAISS Integration:** Performs efficient vector similarity search.
- **LLM Integration:** Generates responses using the Google Gemini API.
- **SQLite Persistence:** Stores questions, answers, and embeddings.
- **Cache HIT/MISS:** Determines whether an existing response can be reused.
- **Duplicate Handling:** Prevents duplicate question entries.
- **Cache Update:** Updates existing cached answers.
- **Cache Delete:** Removes cached entries and rebuilds the FAISS index.
- **Persistent Storage:** Loads previously stored cache records when the application starts.

## Technologies Used

- Python
- Sentence Transformers
- FAISS
- NumPy
- SQLite
- Google Gemini API
- python-dotenv

## Project Structure

```text
semantic-cache-llm/
│
├── data/
│   └── semantic_cache.db
│
├── embeddings.py
├── cache.py
├── database.py
├── llm.py
│
├── test_duplicate.py
├── test_persistence.py
├── test_pipeline.py
├── test_update_delete.py
│
├── .env
├── .gitignore
└── README.md
```

## How It Works

1. The user submits a question.
2. The sentence-transformer model converts the question into a 384-dimensional embedding.
3. FAISS searches for semantically similar cached questions.
4. If similarity exceeds the configured threshold (0.70), the cached answer is returned.
5. If no match is found, the Gemini API generates a new response.
6. The question, answer, and embedding are stored in SQLite.
7. Existing cache entries can also be updated or deleted.

## Installation

Clone the repository:

```bash
git clone https://github.com/renukarandhir/semantic-cache-llm.git
cd semantic-cache-llm
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install sentence-transformers faiss-cpu numpy python-dotenv google-genai
```

## Environment Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your Gemini API key.

## Running the Project

Run the main pipeline test:

```bash
python test_pipeline.py
```

Run the Update/Delete functionality test:

```bash
python test_update_delete.py
```

## Future Enhancements

- Streamlit-based user interface
- FastAPI integration
- Cache performance monitoring
- Configurable similarity thresholds
- Support for additional LLM providers

## Author

Renuka Randhir

GitHub: https://github.com/renukarandhir