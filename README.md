# Semantic Cache for LLM Applications

**A Semantic Caching System to Optimize Large Language Model (LLM) API Usage**

## 1. Project Overview

Semantic Cache is a Python-based caching system designed to reduce redundant API calls in Large Language Model (LLM) applications.

Traditional caching systems rely on exact query matching. Semantic caching uses vector embeddings to identify questions with similar meanings, even when they are expressed differently.

The system converts user queries into numerical embeddings using Sentence Transformers and performs similarity searches using FAISS. If a sufficiently similar query exists in the cache, the previously stored response is returned. Otherwise, a new response is generated using the Gemini API and stored for future retrieval.

## 2. Key Features

- **Semantic Similarity Search:** Identifies semantically similar queries using vector embeddings.
- **FAISS Integration:** Performs efficient similarity searches over stored embeddings.
- **LLM Integration:** Uses the Gemini API to generate responses for cache misses.
- **Persistent Storage:** Stores questions, answers and embeddings using SQLite.
- **Cache Hit and Miss Handling:** Determines whether to retrieve an existing response or generate a new one.
- **Duplicate Prevention:** Prevents duplicate questions from being inserted into the database.
- **Similarity Threshold:** Controls the minimum similarity required to consider a query a cache hit.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector similarity search |
| SQLite | Persistent cache storage |
| Gemini API | LLM response generation |
| NumPy | Numerical operations |
| Streamlit | Application interface |

## 4. System Architecture

The application follows this workflow:

1. User submits a question.
2. The question is converted into a vector embedding.
3. FAISS searches for similar questions in the cache.
4. The similarity score is compared against a predefined threshold.
5. If a match is found (Cache HIT), the stored response is returned.
6. If no match is found (Cache MISS), the Gemini API generates a new response.
7. The question, generated response and embedding are stored in SQLite and the FAISS index.

## 5. Project Structure

```text
semantic-cache-llm/
│
├── app.py
├── cache.py
├── database.py
├── embeddings.py
├── llm.py
├── metrics.py
├── pipeline.py
│
├── test_cache.py
├── test_database.py
├── test_embeddings.py
├── test_llm.py
├── test_persistence.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Gemini API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/renukarandhir/semantic-cache-llm.git
```

### Step 2: Navigate to the Project Directory

```bash
cd semantic-cache-llm
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key. Do not commit the `.env` file to GitHub.

## 7. Testing

The project includes separate test files for validating individual components:

```bash
python test_embeddings.py
python test_cache.py
python test_database.py
python test_llm.py
python test_persistence.py
```

These tests cover embedding generation, cache operations, database functionality, LLM integration and cache persistence.

## 8. Current Development Status

**Status: Work in Progress**

The core semantic caching pipeline, embedding generation, FAISS similarity search, SQLite persistence and Gemini API integration have been implemented.

Further development and testing are ongoing to improve functionality, reliability and application performance.

## 9. Future Enhancements

- Improve cache retrieval accuracy.
- Add detailed cache performance metrics.
- Implement cache expiration and eviction strategies.
- Enhance the application interface.
- Evaluate API cost and response-time improvements.
- Improve error handling and scalability.

## 10. Author

**Renuka Randhir**

B.E. Artificial Intelligence and Data Science

[GitHub](https://github.com/renukarandhir)

---

*This project is developed as a practical exploration of semantic caching, vector similarity search and optimization techniques for LLM applications.*
