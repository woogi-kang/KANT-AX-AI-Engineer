sea = {"name": "바다", "qty": 0}
print(sea.get("phone", "미등록"))
print(sea.get("qty", 1))
print(sea["qty"] or 1)
