
import streamlit as st
import time

from cache import SemanticCache
from llm import generate_answer
from database import load_all_cache


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Semantic Cache AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. THEME SETTINGS
# =====================================================

if "theme" not in st.session_state:
    st.session_state.theme = "Light"


with st.sidebar:

    st.title("🧠 Semantic AI")

    st.caption("Intelligent LLM Caching System")

    st.divider()

    st.subheader("Appearance")

    st.radio(
        "Choose Theme",
        ["Light", "Dark"],
        horizontal=True,
        key="theme"
    )

    st.divider()

    st.caption("POWERED BY")

    st.write("Python · FAISS · Gemini AI")


dark_mode = st.session_state.theme == "Dark"


# =====================================================
# 3. THEME COLORS
# =====================================================

if dark_mode:

    bg = "#0F172A"
    card = "#182338"
    sidebar = "#111C30"
    text = "#F1F5F9"
    muted = "#A1AEC3"
    border = "#2B3A52"
    accent = "#A78BFA"
    input_bg = "#182338"

else:

    bg = "#F4F6FB"
    card = "#FFFFFF"
    sidebar = "#FFFFFF"
    text = "#202B42"
    muted = "#68758C"
    border = "#E1E6F0"
    accent = "#5B4BC4"
    input_bg = "#FFFFFF"


# =====================================================
# 4. CUSTOM CSS
# =====================================================

st.markdown(f"""
<style>

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {{
    background-color: {bg} !important;
    color: {text} !important;
}}

[data-testid="stHeader"] {{
    background-color: {bg} !important;
}}

.block-container {{
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

[data-testid="stSidebar"] {{
    background-color: {sidebar} !important;
    border-right: 1px solid {border};
}}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label {{
    color: {text} !important;
}}

h1, h2, h3, h4, p, label {{
    color: {text};
}}

[data-testid="stCaptionContainer"] {{
    color: {muted} !important;
}}

[data-testid="stMetric"] {{
    background-color: {card} !important;
    border: 1px solid {border};
    border-radius: 14px;
    padding: 20px;
}}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {{
    color: {muted} !important;
}}

[data-testid="stMetricValue"] {{
    color: {text} !important;
    font-weight: 700;
}}

.stTextInput input,
.stTextArea textarea {{
    background-color: {input_bg} !important;
    color: {text} !important;
    border: 1px solid {border} !important;
    border-radius: 10px !important;
}}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {{
    color: {muted} !important;
}}

[data-baseweb="select"] > div {{
    background-color: {input_bg} !important;
    color: {text} !important;
    border-color: {border} !important;
    border-radius: 10px !important;
}}

.stButton > button,
.stFormSubmitButton > button {{
    border-radius: 10px !important;
    border: 1px solid {border} !important;
    min-height: 42px;
    font-weight: 600;
    transition: all 0.2s ease;
}}

.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {{
    background: #5145B8 !important;
    color: white !important;
    border: none !important;
}}

.stButton > button:hover {{
    border-color: {accent} !important;
    transform: translateY(-1px);
}}

.stTabs [data-baseweb="tab-list"] {{
    gap: 15px;
    border-bottom: 1px solid {border};
}}

.stTabs [data-baseweb="tab"] {{
    color: {muted} !important;
    font-weight: 600;
}}

.stTabs [aria-selected="true"] {{
    color: {accent} !important;
    border-bottom-color: {accent} !important;
}}

[data-testid="stExpander"] {{
    background-color: {card} !important;
    border: 1px solid {border} !important;
    border-radius: 10px !important;
}}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {{
    color: {text} !important;
}}

div[data-testid="stForm"] {{
    background-color: {card} !important;
    border: 1px solid {border};
    border-radius: 14px;
    padding: 20px;
}}

hr {{
    border-color: {border} !important;
}}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. INITIALIZE SEMANTIC CACHE
# =====================================================

@st.cache_resource
def load_cache():
    return SemanticCache()


cache = load_cache()


# =====================================================
# 6. INITIALIZE ANALYTICS
# =====================================================

if "cache_hits" not in st.session_state:
    st.session_state.cache_hits = 0

if "cache_misses" not in st.session_state:
    st.session_state.cache_misses = 0

if "response_times" not in st.session_state:
    st.session_state.response_times = []

if "gemini_calls" not in st.session_state:
    st.session_state.gemini_calls = 0


# =====================================================
# 7. APPLICATION HEADER
# =====================================================

st.title("🧠 Semantic Cache for LLM")

st.caption(
    "Intelligent AI-powered caching using semantic similarity. "
    "Reduce redundant LLM calls and improve response efficiency."
)

st.divider()


# =====================================================
# 8. NAVIGATION
# =====================================================

ask_tab, manage_tab, analytics_tab = st.tabs([
    "💬 Ask Questions",
    "🗄️ Cache Management",
    "📊 Performance Analytics"
])


# =====================================================
# TAB 1: ASK QUESTIONS
# =====================================================

with ask_tab:

    st.subheader("Ask Your AI Assistant")

    st.caption(
        "Enter a question to retrieve a cached answer "
        "or generate a new response using Gemini AI."
    )

    question = st.text_area(
        "Your Question",
        placeholder="Example: Explain Artificial Intelligence in simple words...",
        height=120,
        key="question_input"
    )

    if st.button("✨ Generate Answer", type="primary"):

        if question.strip():

            total_start_time = time.perf_counter()

            result = cache.search(question)

            answer = None

            # -----------------------------------------
            # CACHE HIT
            # -----------------------------------------

            if result["hit"]:

                st.session_state.cache_hits += 1

                st.success("✓ CACHE HIT")

                st.metric(
                    "Similarity Score",
                    f"{result['similarity']:.4f}"
                )

                answer = result["answer"]

                st.info("Answer retrieved from existing cache.")

                if "matched_question" in result:

                    st.caption(
                        f"Matched Question: {result['matched_question']}"
                    )

            # -----------------------------------------
            # CACHE MISS
            # -----------------------------------------

            else:

                st.warning("↻ CACHE MISS")

                gemini_start_time = time.perf_counter()

                try:

                    with st.spinner("Generating response using Gemini AI..."):

                        answer = generate_answer(question)

                    gemini_time = (
                        time.perf_counter() - gemini_start_time
                    )

                    st.session_state.cache_misses += 1
                    st.session_state.gemini_calls += 1

                    st.session_state.response_times.append(
                        gemini_time
                    )

                    st.metric(
                        "Gemini Response Time",
                        f"{gemini_time:.2f} seconds"
                    )

                    saved = cache.add(question, answer)

                    if saved:
                        st.success("New answer successfully stored in cache.")

                    else:
                        st.info("Existing cache record was preserved.")

                except Exception as e:

                    st.error(f"Gemini API Error: {e}")
                    st.stop()

            # -----------------------------------------
            # PROCESSING TIME
            # -----------------------------------------

            total_time = time.perf_counter() - total_start_time

            # -----------------------------------------
            # ANSWER DISPLAY
            # -----------------------------------------

            st.divider()

            st.subheader("💡 Generated Answer")

            if len(answer) > 700:

                st.markdown(answer[:700].rsplit(" ", 1)[0] + "...")

                with st.expander("View Full Answer"):

                    st.markdown(answer)

            else:

                st.markdown(answer)

            st.caption(
                f"Total Processing Time: {total_time:.2f} seconds"
            )

        else:

            st.warning("Please enter a question first.")


# =====================================================
# TAB 2: CACHE MANAGEMENT
# =====================================================

with manage_tab:

    st.subheader("🗄️ Cache Management")

    st.caption(
        "Monitor, search, update and delete stored cache records."
    )

    records = load_all_cache()

    total_records = len(records)

    # -----------------------------------------
    # OVERVIEW
    # -----------------------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Cache Records", total_records)

    with col2:
        st.metric(
            "Similarity Threshold",
            f"{cache.similarity_threshold:.2f}"
        )

    st.divider()

    # -----------------------------------------
    # SEARCH
    # -----------------------------------------

    st.subheader("🔍 Search Records")

    search_text = st.text_input(
        "Search by question or answer",
        placeholder="Enter a keyword..."
    )

    filtered_records = [
        record for record in records
        if search_text.lower() in record["question"].lower()
        or search_text.lower() in record["answer"].lower()
    ]

    st.caption(
        f"Showing {len(filtered_records)} of {total_records} records"
    )

    # -----------------------------------------
    # STORED RECORDS
    # -----------------------------------------

    st.subheader("📋 Stored Cache Records")

    if filtered_records:

        for index, record in enumerate(filtered_records, start=1):

            with st.container(border=True):

                st.caption(f"CACHE RECORD #{index}")

                st.markdown(f"**Question:** {record['question']}")

                answer = record["answer"]

                st.markdown("**Answer:**")

                preview_length = 220

                if len(answer) > preview_length:

                    preview = answer[:preview_length].rsplit(" ", 1)[0]

                    st.write(preview + "...")

                    with st.expander("View More"):

                        st.markdown(answer)

                else:

                    st.markdown(answer)

    else:

        st.info("No matching cache records found.")

    st.divider()

    # -----------------------------------------
    # UPDATE RECORD
    # -----------------------------------------

    st.subheader("✏️ Update Cache Record")

    if records:

        questions = [
            record["question"] for record in records
        ]

        selected_question = st.selectbox(
            "Select a question to update",
            questions,
            key="update_question"
        )

        selected_record = next(
            record for record in records
            if record["question"] == selected_question
        )

        with st.form("update_cache_form"):

            st.text_area(
                "Existing Question",
                value=selected_question,
                disabled=True
            )

            new_answer = st.text_area(
                "Updated Answer",
                value=selected_record["answer"],
                height=150
            )

            update_button = st.form_submit_button(
                "Save Changes",
                type="primary"
            )

            if update_button:

                if new_answer.strip():

                    updated = cache.update(
                        selected_question,
                        new_answer
                    )

                    if updated:

                        st.success("Record updated successfully!")
                        st.rerun()

                    else:

                        st.error("Unable to update record.")

                else:

                    st.warning("Answer cannot be empty.")

    else:

        st.info("No records available to update.")

    st.divider()

    # -----------------------------------------
    # DELETE RECORD
    # -----------------------------------------

    st.subheader("🗑️ Delete Cache Record")

    if records:

        delete_question = st.selectbox(
            "Select a record to delete",
            [record["question"] for record in records],
            key="delete_question"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this cache record."
        )

        if st.button("Delete Selected Record"):

            if confirm_delete:

                deleted = cache.delete(delete_question)

                if deleted:

                    st.success("Record deleted successfully!")
                    st.rerun()

                else:

                    st.error("Unable to delete record.")

            else:

                st.warning("Please confirm before deleting.")

    else:

        st.info("No records available to delete.")

    st.divider()

    if st.button("🔄 Refresh Records"):

        st.rerun()


# =====================================================
# TAB 3: PERFORMANCE ANALYTICS
# =====================================================

with analytics_tab:

    st.subheader("📊 Performance Analytics")

    st.caption(
        "Track cache efficiency, response time and Gemini API usage."
    )

    hits = st.session_state.cache_hits
    misses = st.session_state.cache_misses

    total_queries = hits + misses

    # -----------------------------------------
    # CALCULATE METRICS
    # -----------------------------------------

    hit_rate = (
        (hits / total_queries) * 100
        if total_queries > 0
        else 0.0
    )

    average_time = (
        sum(st.session_state.response_times)
        / len(st.session_state.response_times)
        if st.session_state.response_times
        else 0.0
    )

    api_calls_saved = hits

    # -----------------------------------------
    # METRIC CARDS
    # -----------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Queries", total_queries)

    with col2:
        st.metric("Cache HITs", hits)

    with col3:
        st.metric("Cache MISSes", misses)

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric("Cache Hit Rate", f"{hit_rate:.2f}%")

    with col5:
        st.metric("Gemini API Calls Saved", api_calls_saved)

    with col6:
        st.metric(
            "Average Gemini Response Time",
            f"{average_time:.2f} sec"
        )

    st.divider()

    # -----------------------------------------
    # HIT VS MISS
    # -----------------------------------------

    st.subheader("📈 Cache HIT vs MISS")

    st.bar_chart({
        "Queries": {
            "Cache HIT": hits,
            "Cache MISS": misses
        }
    })

    st.divider()

    # -----------------------------------------
    # CACHE EFFICIENCY
    # -----------------------------------------

    st.subheader("⚡ Cache Efficiency")

    st.progress(hit_rate / 100)

    st.caption(f"Cache Efficiency: {hit_rate:.2f}%")

    st.divider()

    # -----------------------------------------
    # RESPONSE TIME
    # -----------------------------------------

    st.subheader("⏱️ Gemini Response Time History")

    if st.session_state.response_times:

        st.line_chart(
            st.session_state.response_times
        )

    else:

        st.info(
            "No response-time data available yet. "
            "Ask new questions to collect performance data."
        )

    st.divider()

    # -----------------------------------------
    # RESET ANALYTICS
    # -----------------------------------------

    st.subheader("Reset Analytics")

    if st.button("🔄 Reset Analytics"):

        st.session_state.cache_hits = 0
        st.session_state.cache_misses = 0
        st.session_state.response_times = []
        st.session_state.gemini_calls = 0

        st.success("Analytics reset successfully!")

        st.rerun()


# =====================================================
# 9. FOOTER
# =====================================================

st.divider()

st.markdown(
    "**Semantic Cache for LLM Applications**",
    text_alignment="center"
)

st.caption(
    "Built with Python  •  Streamlit  •  FAISS  •  Gemini AI"
)
