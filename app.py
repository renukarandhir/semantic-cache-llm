
import streamlit as st
import time

from cache import SemanticCache
from llm import generate_answer


# Initialize Streamlit page
st.set_page_config(
    page_title="Semantic Cache for LLM",
    page_icon="🧠",
    layout="wide"
)


# Initialize semantic cache
@st.cache_resource
def load_cache():
    return SemanticCache()


cache = load_cache()


# Application title
st.title("🧠 Semantic Cache for LLM Applications")

st.write(
    "An intelligent caching system that retrieves "
    "answers using semantic similarity."
)

st.divider()


# User input
st.subheader("Ask a Question")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: What is Artificial Intelligence?",
    height=100
)


# Submit button
if st.button("Get Answer", type="primary"):

    if question.strip():

        # Start total processing timer
        total_start_time = time.perf_counter()

        # Step 1: Search existing cache
        result = cache.search(question)

        # Step 2: Check cache HIT
        if result["hit"]:

            st.success("CACHE HIT")

            st.metric(
                "Similarity Score",
                f"{result['similarity']:.4f}"
            )

            answer = result["answer"]

            st.info("Retrieved answer from existing cache.")

        else:

            st.warning("CACHE MISS")

            # Step 3: Generate answer using Gemini
            gemini_start_time = time.perf_counter()

            try:

                with st.spinner("Generating answer using Gemini..."):

                    answer = generate_answer(question)

                gemini_end_time = time.perf_counter()

                gemini_time = gemini_end_time - gemini_start_time

                st.metric(
                    "Gemini Response Time",
                    f"{gemini_time:.2f} seconds"
                )

                # Step 4: Store response in cache
                cache.add(question, answer)

                st.success("New response saved to cache.")

            except Exception as e:

                st.error(f"Error generating answer: {e}")
                st.stop()

        # Calculate total processing time
        total_end_time = time.perf_counter()

        total_time = total_end_time - total_start_time

        # Display answer
        st.divider()

        st.subheader("Answer")

        st.write(answer)

        st.caption(
            f"Total Processing Time: {total_time:.2f} seconds"
        )

    else:

        st.error("Please enter a question.")
