from langchain_community.document_loaders import WebBaseLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re
import bs4
import os

def load_pdf(directory_path: str):
    docs = []
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            if file.endswith(".pdf"):
                file_path = os.path.join(root, file)
                loader = PyPDFLoader(file_path)
                docs.extend(loader.load())
    return docs

def clean_text(text: str) -> str:
    """
    Clean scraped text by:
    - removing extra spaces
    - removing excessive newlines
    - normalizing whitespace
    - trimming leftover HTML whitespace
    """
    if not text:
        return ""

    # remove html non-breaking spaces, tabs, etc.
    text = text.replace("\xa0", " ").replace("\t", " ")

    # collapse multiple spaces
    text = re.sub(r" {2,}", " ", text)

    # collapse 3+ newlines into 2 (preserve paragraphs)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # remove spaces before and after newlines
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n[ \t]+", "\n", text)

    # strip trailing whitespace
    text = text.strip()

    return text

def load_webpage_clean(url: list):
    loader = WebBaseLoader(web_paths=url)
    docs = loader.load()

    for d in docs:
        d.page_content = clean_text(d.page_content)

    return docs

def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=True
    )
    splits = splitter.split_documents(docs)
    return splits


if __name__ == "__main__": 
    docs = load_webpage_clean(["https://www.maybank.co.id/", "https://www.maybank.co.id/en/corporateinformation", "https://www.maybank.co.id/en/premier/maybank-privilege", "https://www.maybank.co.id/en/Syariah"])
    print(docs[2].page_content)