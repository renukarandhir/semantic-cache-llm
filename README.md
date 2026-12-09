
# 🧠 Semantic Cache for LLM Applications

A Python-based semantic caching system that improves LLM application efficiency by retrieving previously generated responses using semantic similarity. It reduces redundant API calls, avoids unnecessary response generation, and improves response time.

<p align="center">
  <a href="https://semantic-cache-ai.streamlit.app/">
    <strong>🚀 Live Demo</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://github.com/renukarandhir/semantic-cache-llm">
    <strong>💻 GitHub Repository</strong>
  </a>
</p>

---

## 📌 Overview

Traditional caching systems rely on exact text matching, meaning slightly different versions of the same question may trigger unnecessary LLM API calls.

This project implements **Semantic Caching** to identify similar questions based on their meaning rather than their exact wording.

It uses Sentence Transformers to generate text embeddings and FAISS to perform efficient vector similarity searches.

When a user submits a question:

- **Cache HIT:** Retrieves a previously generated answer when a sufficiently similar question exists.
- **Cache MISS:** Generates a new response using the Google Gemini API and stores it for future use.

The application also provides an interactive Streamlit dashboard for cache management and performance monitoring.

## ✨ Key Features

- **Semantic Search:** Identifies similar questions using vector embeddings.
- **Vector Similarity Search:** Uses FAISS for efficient similarity matching.
- **Configurable Threshold:** Controls the minimum similarity required for a cache hit.
- **LLM Integration:** Generates responses using Google Gemini API.
- **Persistent Storage:** Stores questions, answers and embeddings using SQLite.
- **Duplicate Prevention:** Prevents duplicate question insertion.
- **Cache Management:** Supports searching, updating and deleting cache records.
- **Index Synchronization:** Maintains consistency between FAISS and SQLite.
- **Performance Monitoring:** Tracks cache hits, misses and response times.
- **Interactive Dashboard:** Provides Light and Dark themes with expandable answers.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector similarity search |
| NumPy | Numerical operations |
| SQLite | Persistent cache storage |
| Google Gemini API | LLM response generation |
| Streamlit | Interactive web dashboard |

## 🏗️ System Architecture

```text
                 User Question
                       |
                       v
              Streamlit Interface
                       |
                       v
              Generate Embedding
             (Sentence Transformers)
                       |
                       v
                  FAISS Search
                       |
                       v
              Similarity Comparison
                (Threshold 0.70)
                       |
                 +-----+-----+
                 |           |
              CACHE HIT   CACHE MISS
                 |           |
                 v           v
            Retrieve     Gemini API
            Cached           |
            Answer           v
                 |       Generate Answer
                 |           |
                 |           v
                 |      SQLite Storage
                 |           |
                 +-----+-----+
                       |
                       v
                 Display Answer
```

### Processing Workflow

1. The user submits a natural-language question.
2. Sentence Transformers converts the question into a 384-dimensional embedding.
3. FAISS searches for the most similar cached question.
4. The similarity score is compared against the configured threshold of `0.70`.
5. If the threshold is satisfied, the existing answer is retrieved.
6. Otherwise, Google Gemini generates a new response.
7. The new question, answer and embedding are stored in SQLite.
8. The FAISS index is synchronized with the stored cache records.

---

## 📸 Application Screenshots

### 1. Main Application

The main dashboard provides access to the AI assistant, cache management and performance analytics. It also supports Light and Dark themes.

![Main Application](screenshots/main_application.png)

### 2. Cache HIT

Retrieves an existing response when a semantically similar question is found, avoiding an unnecessary Gemini API call.

![Cache HIT](screenshots/cache_hit.png)

### 3. Cache Management

Provides an overview of stored cache records and allows users to search, update and delete records.

![Cache Management](screenshots/cache_management.png)

### 4. Stored Cache Records

Displays stored questions and their corresponding answers with expandable previews for viewing complete responses.

![Stored Cache](screenshots/stored_cache.png)

### 5. Update Cache

Allows users to modify an existing cached answer and save the updated record.

![Update Cache](screenshots/update_cache.png)

### 6. Delete Cache

Allows users to select and delete unwanted cache records with confirmation.

![Delete Cache](screenshots/delete_cache.png)

### 7. Performance Analytics

Displays cache hit rate, total queries, cache hits, cache misses, Gemini API calls saved and response-time trends.

![Performance Analytics](screenshots/performance_analytics.png)

---

## 📊 Application Modules

### 1. Ask Questions
- Submit natural-language questions.
- Identify Cache HIT and Cache MISS operations.
- Retrieve cached responses or generate new Gemini responses.
- Display similarity scores.
- Monitor processing and Gemini response time.

### 2. Cache Management
- View stored cache records.
- Search questions and answers.
- Expand full answers when required.
- Update existing cache records.
- Delete selected records.
- Prevent duplicate question insertion.

### 3. Performance Analytics
- Total queries processed.
- Cache HIT and MISS counts.
- Cache hit rate.
- Gemini API calls saved.
- Average Gemini response time.
- Cache performance visualizations.

### 4. User Interface
- Light and Dark modes.
- Interactive Streamlit dashboard.
- Organized navigation tabs.
- Compact answer previews.
- Expandable full responses.

---

## 📁 Project Structure

```text
semantic-cache-llm/
│
├── app.py
├── cache.py
├── embeddings.py
├── database.py
├── llm.py
├── metrics.py
├── pipeline.py
│
├── screenshots/
│   ├── main_application.png
│   ├── cache_hit.png
│   ├── cache_management.png
│   ├── stored_cache.png
│   ├── update_cache.png
│   ├── delete_cache.png
│   └── performance_analytics.png
│
├── test_cache.py
├── test_database.py
├── test_duplicate.py
├── test_embeddings.py
├── test_llm.py
├── test_persistence.py
├── test_pipeline.py
├── test_update_delete.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/renukarandhir/semantic-cache-llm.git

cd semantic-cache-llm
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain your API key from Google AI Studio.

**Important:** Never commit your actual `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your local browser.

---

## 🧪 Testing

The project includes individual test scripts to validate core functionality.

Run the tests using:

```bash
python test_embeddings.py
python test_cache.py
python test_database.py
python test_duplicate.py
python test_persistence.py
python test_pipeline.py
python test_update_delete.py
```

---

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

- **Live Application:** https://semantic-cache-ai.streamlit.app/
- **Source Code:** https://github.com/renukarandhir/semantic-cache-llm

The Gemini API key is configured through Streamlit Cloud Secrets rather than being hardcoded into the application.

---

## 🔮 Future Enhancements

- LLM API cost estimation and optimization.
- Support for multiple LLM providers.
- Advanced cache eviction strategies.
- Persistent performance analytics across sessions.
- FastAPI integration for API-based access.
- Improved cache retrieval and response-time optimization.

---

## 👩‍💻 Author

**Renuka Randhir**

B.E. Artificial Intelligence and Data Science

GitHub: [renukarandhir](https://github.com/renukarandhir)

---

<p align="center">
  <strong>Built with Python, FAISS, Sentence Transformers, SQLite and Google Gemini AI.</strong>
</p>
