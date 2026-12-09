from desk.loader import load_complaints
complaints, refused = load_complaints("data/complaints.csv")
print(f"Loaded {len(complaints)} complaints, refused {len(refused)}")
for row in refused:
    print(f"Row {row['row']} refused: {row['reason']}")
