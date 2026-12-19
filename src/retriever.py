from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from vector_store import vector_store
from text_splitter import chunks
from sentence_transformers import CrossEncoder

semantic_retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 8,
        "fetch_k": 20,
        "lambda_mult": 0.5
    }
)

bm25_retriever = BM25Retriever.from_documents(chunks)
bm25_retriever.k = 8

hybrid_retriever = EnsembleRetriever(
    retrievers=[bm25_retriever, semantic_retriever],
    weights=[0.5, 0.5]
)

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def retrieve_context(query):
    results = hybrid_retriever.invoke(query)
    pairs = [(query, doc.page_content) for doc in results]

    scores = reranker.predict(pairs)

    reranked_results = sorted(
    zip(results, scores),
    key=lambda x: x[1],
    reverse=True
    )

    return [doc for doc, score in reranked_results[:4]]

# if __name__ == "__main__":
#     query = "Which online betting platform provides a welcome bonus of up to $1000 in bonus bets for new customers' first losses, runs NBA betting promotions, and is anticipated to extend the same sign-up offer to new users in Vermont, as reported by both CBSSports.com and Sporting News?"
#     results = retrieve_context(query)

#     for i, doc in enumerate(results):
#         print(f"\nResult {i+1}:")
#         print("Title:", doc.metadata["title"])
#         print("Content:", doc.page_content)
#         print("Source:", doc.metadata["source"])
#         print("URL:", doc.metadata["url"])

#     print("\nBM25 RESULTS:")
#     for i, doc in enumerate(bm25_retriever.invoke(query)):
#         print(f"\nResult {i+1}:")
#         print("Title:", doc.metadata["title"])
#         print("Content:", doc.page_content)

#     print("\nSEMANTIC RESULTS:")
#     for i, doc in enumerate(semantic_retriever.invoke(query)):
#         print(f"\nResult {i+1}:")
#         print("Title:", doc.metadata["title"])
#         print("Content:", doc.page_content)
