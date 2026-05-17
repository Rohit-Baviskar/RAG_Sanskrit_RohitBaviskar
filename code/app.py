
import streamlit as st
from retrieval.hybrid_retriever import hybrid_search
from generator.response_generator import generate_answer

st.set_page_config(page_title="VedRAG")

st.title("VedRAG - Sanskrit Semantic RAG")

query = st.text_input("Ask a question")

if st.button("Search"):
    docs = hybrid_search(query)
    answer = generate_answer(query, docs)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Retrieved Context")
    for d in docs:
        st.write(d)
