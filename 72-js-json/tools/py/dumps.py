import json

latte = {"name": "라떼", "price": 5000, "hot": True, "memo": None}
print(json.dumps(latte, ensure_ascii=False))
