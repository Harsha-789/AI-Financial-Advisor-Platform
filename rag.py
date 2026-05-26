import streamlit as st
import pandas as pd
import tempfile
import ollama

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

from ner_model import extract_entities


def show_rag():

    st.title("RAG PDF Analyzer")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None

    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = False

    if uploaded_file is not None and not st.session_state.pdf_processed:

        st.success("PDF uploaded successfully")

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.read())
            pdf_path = temp_file.name

        with st.spinner("Loading PDF..."):

            loader = PyPDFLoader(pdf_path)
            documents = loader.load()

        st.success("PDF loaded")

        with st.spinner("Splitting text..."):

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=250,
                chunk_overlap=20
            )

            docs = text_splitter.split_documents(documents)

        st.success("Text split completed")

        with st.spinner("Creating vector database..."):

            embeddings = OllamaEmbeddings(
                model="nomic-embed-text"
            )

            vectorstore = Chroma.from_documents(
                docs,
                embeddings
            )

            st.session_state.vectorstore = vectorstore
            st.session_state.pdf_processed = True

        st.success("PDF processed successfully")

    if st.session_state.vectorstore is not None:

        query = st.text_input(
            "Ask a question about the PDF"
        )

        if query:

            with st.spinner("Retrieving relevant context..."):

                retriever = st.session_state.vectorstore.as_retriever(
                    search_kwargs={"k": 1}
                )

                relevant_docs = retriever.invoke(query)

                context = "\n\n".join(
                    [
                        doc.page_content
                        for doc in relevant_docs
                    ]
                )

            with st.spinner("Generating AI response..."):

                response = ollama.chat(
                    model="phi3",
                    messages=[
                        {
                            "role": "system",
                            "content": """
                            You are a financial document analysis assistant.
                            Use only the provided context.
                            Answer in 3 to 5 short bullet points only.
                            Keep the answer concise and easy to understand.
                            """
                        },
                        {
                            "role": "user",
                            "content": f"""
                            Context:
                            {context}

                            Question:
                            {query}
                            """
                        }
                    ]
                )

                answer = response["message"]["content"]

            st.subheader("AI Response")
            st.write(answer)

            st.markdown("---")

            st.subheader("Retrieved Context")

            for i, doc in enumerate(relevant_docs):

                with st.expander(
                    f"Context Chunk {i + 1}"
                ):

                    st.write(doc.page_content)

            st.markdown("---")

            st.subheader("Named Entity Recognition (NER)")

            ner_text = query + " " + context

            entities = extract_entities(
                ner_text
            )

            if len(entities) > 0:

                entity_df = pd.DataFrame(
                    entities
                )

                st.dataframe(
                    entity_df,
                    use_container_width=True
                )

            else:

                st.info(
                    "No entities detected."
                )

    if st.button("Clear PDF Cache"):

        st.session_state.vectorstore = None
        st.session_state.pdf_processed = False

        st.success(
            "PDF cache cleared. Upload a new PDF."
        )