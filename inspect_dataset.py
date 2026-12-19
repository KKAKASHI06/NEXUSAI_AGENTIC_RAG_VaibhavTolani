import json
from pathlib import Path

data_dir = Path(__file__).parent / "dataset"

for filename in ["corpus.json", "MultiHopRAG.json"]:
    path = data_dir / filename

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    print(f"\n{'=' * 50}")
    print(filename)
    print("Type:", type(data).__name__)
    print("Number of entries:", len(data))

    if isinstance(data, dict):
        print("Keys:", list(data.keys())[:10])
        first_key = next(iter(data), None)

        if first_key is not None:
            print("First entry:", data[first_key])

    elif isinstance(data, list) and data:
        print("First entry:", data[0])