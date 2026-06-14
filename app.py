import streamlit as st
import tempfile

from utils.pdf_loader import load_pdf
from utils.chunker import split_text
from utils.embeddings import create_embeddings
from utils.vector_store import build_index, search_chunks
from utils.llm import generate_answer

st.set_page_config(
    page_title="PDF RAG Assistant",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

st.title("📄 Multi-PDF RAG Assistant")
st.write("Upload one or more PDFs and ask questions.")

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    all_pages = []

    for uploaded_file in uploaded_files:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp_file:

            tmp_file.write(uploaded_file.read())
            pdf_path = tmp_file.name

        pages = load_pdf(pdf_path)

        all_pages.extend(pages)

    st.success(
        f"{len(uploaded_files)} PDF(s) uploaded successfully!"
    )

    if len(all_pages) == 0:

        st.error(
            "No text could be extracted from uploaded PDFs."
        )

        st.stop()

    chunks = split_text(all_pages)

    vectors = create_embeddings(
        [chunk["text"] for chunk in chunks]
    )

    index = build_index(vectors)

    question = st.chat_input(
        "Ask a question about the PDFs..."
    )

    if question:

        question_vector = create_embeddings(
            [question]
        )

        results = search_chunks(
            index,
            question_vector,
            chunks,
            k=5
        )

        context = "\n".join(
            [chunk["text"] for chunk in results]
        )

        with st.spinner("Thinking..."):

            answer = generate_answer(
                context,
                question
            )

        st.session_state.history.append(
            {
                "question": question,
                "answer": answer,
                "sources": results
            }
        )

for chat in st.session_state.history:

    with st.chat_message("user"):
        st.write(chat["question"])

    with st.chat_message("assistant"):

        st.write(chat["answer"])

        with st.expander("📚 Sources Used"):

            for i, chunk in enumerate(
                chat["sources"],
                start=1
            ):

                st.markdown(
                    f"**Source {i} — Page {chunk['page']}**"
                )

                st.write(
                    chunk["text"]
                )

                st.divider()