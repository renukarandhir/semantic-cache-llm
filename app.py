
import streamlit as st
import time

from cache import SemanticCache
from llm import generate_answer
from database import load_all_cache


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Semantic Cache for LLM",
    page_icon="🧠",
    layout="wide"
)


# ==========================================
# 2. INITIALIZE SEMANTIC CACHE
# ==========================================

@st.cache_resource
def load_cache():
    return SemanticCache()


cache = load_cache()


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("🧠 Semantic Cache for LLM Applications")

st.write(
    "An intelligent caching system that retrieves "
    "answers using semantic similarity."
)

st.divider()


# ==========================================
# 4. CREATE APPLICATION TABS
# ==========================================

ask_tab, manage_tab = st.tabs([
    "💬 Ask Questions",
    "🗄️ Cache Management"
])


# ==========================================
# TAB 1: ASK QUESTIONS
# ==========================================

with ask_tab:

    st.subheader("Ask a Question")

    question = st.text_area(
        "Enter your question:",
        placeholder="Example: What is Artificial Intelligence?",
        height=100
    )

    if st.button("Get Answer", type="primary"):

        if question.strip():

            total_start_time = time.perf_counter()

            # Step 1: Search existing cache
            result = cache.search(question)

            # Step 2: Check CACHE HIT
            if result["hit"]:

                st.success("CACHE HIT")

                st.metric(
                    "Similarity Score",
                    f"{result['similarity']:.4f}"
                )

                answer = result["answer"]

                st.info("Retrieved answer from existing cache.")

                if "matched_question" in result:
                    st.caption(
                        f"Matched Question: {result['matched_question']}"
                    )

            else:

                st.warning("CACHE MISS")

                # Step 3: Generate answer using Gemini
                gemini_start_time = time.perf_counter()

                try:

                    with st.spinner(
                        "Generating answer using Gemini..."
                    ):

                        answer = generate_answer(question)

                    gemini_end_time = time.perf_counter()

                    gemini_time = (
                        gemini_end_time - gemini_start_time
                    )

                    st.metric(
                        "Gemini Response Time",
                        f"{gemini_time:.2f} seconds"
                    )

                    # Step 4: Store answer in cache
                    saved = cache.add(question, answer)

                    if saved:
                        st.success("New response saved to cache.")
                    else:
                        st.warning(
                            "This question already exists in the cache."
                        )

                except Exception as e:

                    st.error(f"Error generating answer: {e}")
                    st.stop()

            # Step 5: Calculate total processing time
            total_time = time.perf_counter() - total_start_time

            # Step 6: Display answer
            st.divider()

            st.subheader("Answer")

            st.write(answer)

            st.caption(
                f"Total Processing Time: {total_time:.2f} seconds"
            )

        else:

            st.error("Please enter a question.")


# ==========================================
# TAB 2: CACHE MANAGEMENT DASHBOARD
# ==========================================

with manage_tab:

    st.subheader("🗄️ Cache Management Dashboard")

    st.write(
        "View, search, update and delete stored cache records."
    )

    # Load latest records from SQLite
    records = load_all_cache()

    # ======================================
    # DASHBOARD STATISTICS
    # ======================================

    total_records = len(records)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Cache Records",
            total_records
        )

    with col2:
        st.metric(
            "Similarity Threshold",
            f"{cache.similarity_threshold:.2f}"
        )

    st.divider()

    # ======================================
    # SEARCH CACHE RECORDS
    # ======================================

    st.subheader("🔍 Search Cache Records")

    search_text = st.text_input(
        "Search by question or answer:",
        placeholder="Enter a keyword..."
    )

    filtered_records = [
        record for record in records
        if search_text.lower() in record["question"].lower()
        or search_text.lower() in record["answer"].lower()
    ]

    st.write(
        f"Showing {len(filtered_records)} of {total_records} records"
    )

    # ======================================
    # DISPLAY ALL CACHE RECORDS
    # ======================================

    st.subheader("📋 Stored Cache Records")

    if filtered_records:

        display_records = []

        for index, record in enumerate(filtered_records, start=1):

            display_records.append({
                "ID": index,
                "Question": record["question"],
                "Answer": record["answer"]
            })

        st.dataframe(
            display_records,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No cache records found.")

    st.divider()

    # ======================================
    # UPDATE CACHE RECORD
    # ======================================

    st.subheader("✏️ Update Cache Record")

    if records:

        questions = [
            record["question"] for record in records
        ]

        selected_question = st.selectbox(
            "Select a question to update:",
            questions,
            key="update_question"
        )

        # Find selected record
        selected_record = next(
            record for record in records
            if record["question"] == selected_question
        )

        with st.form("update_cache_form"):

            st.text_area(
                "Existing Question:",
                value=selected_question,
                disabled=True
            )

            new_answer = st.text_area(
                "Edit Answer:",
                value=selected_record["answer"],
                height=150
            )

            update_button = st.form_submit_button(
                "Update Cache",
                type="primary"
            )

            if update_button:

                if new_answer.strip():

                    updated = cache.update(
                        selected_question,
                        new_answer
                    )

                    if updated:

                        st.success(
                            "Cache record updated successfully!"
                        )

                        st.rerun()

                    else:

                        st.error("Unable to update cache record.")

                else:

                    st.error("Answer cannot be empty.")

    else:

        st.info("No records available to update.")

    st.divider()

    # ======================================
    # DELETE CACHE RECORD
    # ======================================

    st.subheader("🗑️ Delete Cache Record")

    if records:

        delete_question = st.selectbox(
            "Select a question to delete:",
            [record["question"] for record in records],
            key="delete_question"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this cache record."
        )

        if st.button(
            "Delete Selected Record",
            type="secondary"
        ):

            if confirm_delete:

                deleted = cache.delete(delete_question)

                if deleted:

                    st.success(
                        "Cache record deleted successfully!"
                    )

                    st.rerun()

                else:

                    st.error("Unable to delete cache record.")

            else:

                st.warning(
                    "Please confirm before deleting the record."
                )

    else:

        st.info("No records available to delete.")

    # ======================================
    # REFRESH DASHBOARD
    # ======================================

    st.divider()

    if st.button("🔄 Refresh Dashboard"):

        st.rerun()
