import json
from pathlib import Path

# Locate the dataset folder
data_dir = Path(__file__).parent / "dataset"

# Load corpus
with open(data_dir / "corpus.json", "r", encoding="utf-8") as f:
    corpus = json.load(f)

# Load questions
with open(data_dir / "MultiHopRAG.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

# Select the first question
question = questions[0]

print("QUERY:")
print(question["query"])

print("\nANSWER:")
print(question["answer"])

print("\nQUESTION TYPE:")
print(question["question_type"])

# Display supporting evidence
print("\nSUPPORTING EVIDENCE:")

for evidence in question["evidence_list"]:
    print("\nTitle:", evidence["title"])
    print("Source:", evidence["source"])
    print("Fact:", evidence["fact"])

# Create a set containing all corpus document titles
corpus_titles = {doc["title"] for doc in corpus}

# Check whether each evidence document exists in the corpus
print("\nEVIDENCE MATCHING:")

for evidence in question["evidence_list"]:
    title = evidence["title"]
    print(title, "->", title in corpus_titles)