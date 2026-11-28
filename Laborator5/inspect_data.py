
import json

with open("tesco_sample.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("Tipul datelor:", type(data))
print("Numărul de produse:", len(data))

print("\nPrimul produs:")
print(json.dumps(data[0], indent=4, ensure_ascii=False))
