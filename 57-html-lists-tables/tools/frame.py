# The timetable from slide "table-3x3" as a pandas DataFrame (chapter 45) and the HTML pandas writes for it.
import pandas as pd

week = pd.DataFrame({"1교시": ["파이썬", "Docker"], "2교시": ["SQL", "파이썬"]}, index=["월요일", "화요일"])
print(week)
print(week.to_html())
