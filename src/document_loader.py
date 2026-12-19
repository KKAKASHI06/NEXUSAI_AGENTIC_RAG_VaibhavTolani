from pathlib import Path
from langchain_community.document_loaders import JSONLoader

data_path = Path(__file__).parent.parent / "dataset" / "corpus.json"

loader = JSONLoader(
    file_path=str(data_path),
    jq_schema=".[]",
    content_key="body"
)

documents = loader.load()
