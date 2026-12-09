# 🧠 Semantic Cache for LLM Applications

A Python-based semantic caching system that reduces redundant Large Language Model (LLM) API calls by retrieving previously generated responses using semantic similarity.

**Live Demo:** https://semantic-cache-ai.streamlit.app/

**GitHub Repository:** https://github.com/renukarandhir/semantic-cache-llm

---

## 🚀 Overview

Semantic Cache improves LLM response efficiency by identifying semantically similar user queries instead of relying on exact text matching.

The application converts questions into vector embeddings using Sentence Transformers and searches for similar queries using FAISS.

- **Cache HIT:** Retrieves an existing answer from the cache.
- **Cache MISS:** Generates a new response using the Google Gemini API and stores it for future retrieval.

The application includes a Streamlit dashboard for interacting with the system and managing cached responses.

## ✨ Key Features

- Semantic similarity-based question matching.
- Sentence Transformers for text embeddings.
- FAISS vector similarity search.
- Configurable similarity threshold.
- Gemini API integration for new responses.
- SQLite database for cache persistence.
- Duplicate question prevention.
- Cache record update and delete operations.
- Automatic FAISS index synchronization.
- Cache search and management dashboard.
- Cache HIT/MISS performance analytics.
- Response time monitoring.
- Light and Dark mode interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| NumPy | Numerical operations |
| SQLite | Database storage |
| Google Gemini API | LLM response generation |
| Streamlit | Web application |

## ⚙️ System Architecture

1. User submits a question through the Streamlit interface.
2. Sentence Transformer converts the question into a 384-dimensional embedding.
3. FAISS searches for semantically similar cached questions.
4. The similarity score is compared against the configured threshold (0.70).
5. On a Cache HIT, the previously stored answer is retrieved.
6. On a Cache MISS, Gemini generates a new response.
7. The question, answer and embedding are stored in SQLite.
8. The FAISS index is maintained in synchronization with cache records.

## 📊 Application Modules

### 1. Ask Questions
- Submit natural-language questions.
- View Cache HIT or Cache MISS status.
- Retrieve cached responses or generate new Gemini responses.
- Monitor response time and similarity score.

### 2. Cache Management
- View stored cache records.
- Search questions and answers.
- Expand long answers when required.
- Update existing records.
- Delete selected records.

### 3. Performance Analytics
- Total query count.
- Cache HIT and MISS counts.
- Cache hit rate.
- Gemini API calls saved.
- Average Gemini response time.
- Performance charts.

### 4. User Interface
- Light and Dark themes.
- Responsive Streamlit dashboard.
- Compact cache previews with expandable answers.

## 🖥️ Screenshots

Screenshots of the deployed application will be added here.

| Ask Questions | Cache Management |
|---|---|
| Add `screenshots/ask-questions.png` | Add `screenshots/cache-management.png` |

| Performance Analytics | Dark Mode |
|---|---|
| Add `screenshots/analytics.png` | Add `screenshots/dark-mode.png` |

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

## 💻 Installation and Setup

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

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Keep your API key private. Never upload your actual `.env` file to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

## 🧪 Testing

The project includes individual test scripts for validating core functionality.

```bash
python test_embeddings.py
python test_cache.py
python test_database.py
python test_duplicate.py
python test_persistence.py
python test_pipeline.py
python test_update_delete.py
```

## 🌐 Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:** https://semantic-cache-ai.streamlit.app/

## 🔮 Future Improvements

- API cost estimation and optimization.
- Support for multiple LLM providers.
- Advanced cache eviction strategies.
- Persistent analytics across application sessions.
- FastAPI integration.

## 👩‍💻 Author

**Renuka Randhir**

GitHub: https://github.com/renukarandhir

LinkedIn: Add your LinkedIn profile URL here.
