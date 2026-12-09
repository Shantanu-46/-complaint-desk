import asyncio

from desk.llm import classify, make_client
from desk.loader import load_complaints

complaints, refused = load_complaints("data/complaints.csv")
print(f"Loaded {len(complaints)} complaints, refused {len(refused)}")
for row in refused:
    print(f"Row {row['row']} refused: {row['reason']}")


client ,model = make_client()
first = complaints[0]
triage,usage = asyncio.run(classify(client ,model,first.text))
print("\nComplaint:",first.text)
print("Triage :", triage)
print("Usage:",usage)