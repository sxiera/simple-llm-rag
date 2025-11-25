from langchain_openai import AzureOpenAIEmbeddings
from langchain_chroma import Chroma
import os
from .loader import load_webpage_clean, split_docs
from .config import EMBEDDING_MODEL_NAME, AZURE_OPENAI_API_KEY, AZURE_OPENAI_API_BASE, AZURE_OPENAI_API_VERSION, VECTOR_STORE_PATH

def get_embeddings():
    return AzureOpenAIEmbeddings(
        model=EMBEDDING_MODEL_NAME,
        api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_API_BASE,
        openai_api_version=AZURE_OPENAI_API_VERSION,
    )

def get_vector_store():
    embeddings = get_embeddings()
    store = Chroma(
        persist_directory=VECTOR_STORE_PATH,
        embedding_function=embeddings
    )
    return store

def ingest_data():
    print("Starting ingestion process...")
    embeddings = get_embeddings()
    store = Chroma(
        persist_directory=VECTOR_STORE_PATH,
        embedding_function=embeddings
    )
    
    all_docs = []
    
    # Load URLs
    url_file_path = "rawdata/link/urls.txt"
    if os.path.exists(url_file_path):
        with open(url_file_path, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
        print(f"Scraping {len(urls)} URLs from {url_file_path}...")
        web_docs = load_webpage_clean(urls)
        all_docs.extend(web_docs)
    
    # Load PDFs
    pdf_dir_path = "rawdata/pdf"
    if os.path.exists(pdf_dir_path):
        # print(f"Loading PDFs from {pdf_dir_path}...")
        from .loader import load_pdf
        pdf_docs = load_pdf(pdf_dir_path)
        print(f"Loaded {len(pdf_docs)} PDF pages.")
        all_docs.extend(pdf_docs)

    if not all_docs:
        print("No documents found to ingest.")
        return

    splits = split_docs(all_docs)
    
    print(f"Adding {len(splits)} documents to vector store...")
    store.add_documents(splits)
    print("Ingestion complete!")

if __name__ == "__main__": 
    ingest_data()
    
    # Test retrieval
    store = get_vector_store()
    results = store.similarity_search("Maybank", k=1)
    print(f"Test retrieval: {results[0].page_content[:100]}...")

    embed = get_embeddings()
    input_text = "The meaning of life is 42"
    vector = embed.embed_query(input_text)
    print(vector[:3])

