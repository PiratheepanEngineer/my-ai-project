tickets = [
    {"id": 1, "wait": 12, "premium": False},
    {"id": 2, "wait": 3, "premium": True},
    {"id": 3, "wait": 2, "premium": False}
]

def triage(tickets):
    if tickets["wait"] > 10:
        return "High"
    elif tickets["premium"]:
        return "Medium"
    return "Low"

counts = {}
for t in tickets:
    level = triage(t)
    counts[level] = counts.get(level, 0) + 1
    print(f"Ticket ID: {t['id']}, Wait: {t['wait']} minutes, Premium: {t['premium']}, Priority: {level}")

print("Summary:", counts)