import json
from pathlib import Path
from agent import agent

data_path = Path(__file__).parent.parent / "dataset" / "MultiHopRAG.json"

with open(data_path, "r", encoding="utf-8") as f:
    benchmark = json.load(f)

test_questions = benchmark[:10]

print("\nQuestions selected for evaluation:", len(test_questions))

for i, item in enumerate(test_questions, start=1):
    print(f"\n{'=' * 80}")
    print(f"QUESTION {i} ({item['question_type']})")
    print(f"{'=' * 80}")

    print("\nQuery:", item["query"])
    print("Expected Answer:", item["answer"])

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": item["query"]}
        ]
    })

    final_answer = response["messages"][-1].content

    if isinstance(final_answer, list):
        final_answer = "\n".join(
            block["text"]
            for block in final_answer
            if isinstance(block, dict) and block.get("type") == "text"
        )

    print("\nAgent Answer:")
    print(final_answer)