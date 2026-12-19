from langchain.tools import tool
from retriever import retrieve_context

@tool
def search_documents(query: str) -> str:
    """Search the document collection and retrieve the six most relevant passages with their sources."""

    documents = retrieve_context(query)

    results = []

    for doc in documents:
        results.append(
            f"Title: {doc.metadata.get('title')}\n"
            f"Source: {doc.metadata.get('source')}\n"
            f"URL: {doc.metadata.get('url')}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(results)

# if __name__ == "__main__":
#     result = search_documents.invoke({
#         "query": "Who founded FTX?"
#     })

#     print(result)