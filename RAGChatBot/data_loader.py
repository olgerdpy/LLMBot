from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TextSplitter, RecursiveCharacterTextSplitter

loader = PyPDFLoader("RAGChatBot/data/tech_docs_refr.pdf")
documents = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
documents = text_splitter.split_documents(documents)


