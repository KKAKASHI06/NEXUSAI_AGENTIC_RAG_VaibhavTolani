from document_loader import documents
import json
from pathlib import Path

data_path = Path(__file__).parent.parent / "dataset" / "corpus.json"

with open(data_path, "r", encoding="utf-8") as f:
    corpus = json.load(f)

for document, article in zip(documents, corpus):
    document.metadata.update({
        "title": article["title"],
        "author": article["author"],
        "source": article["source"],
        "url": article["url"],
        "category": article["category"],
        "published_at": article["published_at"]
    })
