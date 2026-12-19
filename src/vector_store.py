from langchain_chroma import Chroma
from embeddings import embedding_model
from text_splitter import chunks

vector_store = Chroma(
    collection_name="multihop_rag",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)

# batch_size = 1000

# for i in range(0, len(chunks), batch_size):
#     vector_store.add_documents(chunks[i:i + batch_size])

# print("Total stored chunks:", vector_store._collection.count())