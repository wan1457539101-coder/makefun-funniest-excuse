import os

LINE = "I set three alarms; they unionized and negotiated a later start time."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
