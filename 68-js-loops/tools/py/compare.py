# Python side of the comparison slides (chapter 18), run with: uv run tools/py/compare.py  (or python3)
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(5, 0, -1)))

count = 1
while count <= 3:
    print(f"{count}번째")
    count += 1
print("끝, count는", count)

total = 0
for i in range(1, 11):
    total += i
print(f"1부터 10까지 더하면 {total}")
