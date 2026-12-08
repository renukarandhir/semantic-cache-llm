# Semantic Cache for LLM Applications

## Overview

Semantic Cache is a Python-based project designed to reduce redundant Large Language Model (LLM) API calls by storing and retrieving responses based on semantic similarity.

Instead of relying on exact text matching, the application generates sentence embeddings and uses FAISS to identify semantically similar questions. If a matching response is found, it is retrieved from the cache. Otherwise, a new response is generated using the Google Gemini API and stored in an SQLite database.

The project also includes a Streamlit-based web interface that allows users to interact with the semantic cache and manage stored records.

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
- **Streamlit Web Interface:** Provides an interactive interface for submitting questions and viewing answers.
- **Cache Management Dashboard:** Displays and manages stored cache records.
- **Search Cache Records:** Searches stored questions and answers using keywords.
- **Response Time Monitoring:** Measures Gemini response time and total processing time.

## Technologies Used

- Python
- Sentence Transformers
- FAISS
- NumPy
- SQLite
- Google Gemini API
- python-dotenv
- Streamlit

## Project Structure

```text
semantic-cache-llm/
│
├── data/
│   └── semantic_cache.db
│
├── app.py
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

1. The user submits a question through the Streamlit interface.
2. The Sentence Transformer model converts the question into a 384-dimensional embedding.
3. FAISS searches for semantically similar cached questions.
4. If the similarity score exceeds the configured threshold (0.70), the cached answer is retrieved.
5. If no sufficiently similar question is found, the Google Gemini API generates a new response.
6. The question, answer, and embedding are stored in the SQLite database.
7. The application retrieves previously stored records when initialized.
8. Users can view, search, update, and delete cached records through the Cache Management Dashboard.
9. When a record is deleted, the FAISS index is rebuilt to maintain synchronization with the database.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/renukarandhir/semantic-cache-llm.git

cd semantic-cache-llm
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install sentence-transformers faiss-cpu numpy python-dotenv google-genai streamlit
```

## Environment Configuration

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your actual API key.

**Note:** Keep your `.env` file private. Do not upload API keys to GitHub.

## Running the Project

### 1. Run the Streamlit Application

Start the web application using:

```bash
streamlit run app.py
```

The application will open in your default browser.

### 2. Ask Questions

- Enter a question in the input box.
- The application searches the existing semantic cache.
- If a matching response is found, it displays CACHE HIT.
- Otherwise, it displays CACHE MISS and generates a new response using Gemini.
- Newly generated responses are stored in SQLite.

### 3. Manage Cache Records

Open the **Cache Management** tab to:

- View all stored questions and answers.
- Search cache records using keywords.
- Update existing cached answers.
- Delete selected cache records.
- Refresh the dashboard to view the latest records.

## Testing

The project includes individual test scripts for validating different functionalities.

Run the main pipeline test:

```bash
python test_pipeline.py
```

Test duplicate prevention:

```bash
python test_duplicate.py
```

Test database persistence:

```bash
python test_persistence.py
```

Test cache update and delete functionality:

```bash
python test_update_delete.py
```

## Future Enhancements

- Cache HIT/MISS analytics dashboard.
- API cost and usage tracking.
- Cache performance visualization.
- Configurable similarity thresholds.
- FastAPI integration.
- Support for additional LLM providers.

## Author

**Renuka Randhir**

GitHub: https://github.com/renukarandhir