cap = 250.0
items = [("food", 45.0), ("transport", 18.5)]
spent = sum(V for _, v in items)
print("Spent:", spent, "Remaining:", round(cap - spent, 2))
import json
print(json.dumps({"spent": spent, "left": round(cap - spent, 2)}))
