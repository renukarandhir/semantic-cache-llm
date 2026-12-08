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
3. FAISS
