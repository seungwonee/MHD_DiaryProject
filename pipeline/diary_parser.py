from pathlib import Path
from datetime import datetime

class DiaryEntry:
    def __init__(self, date, text, metadata):
        self.date = date
        self.text = text
        self.metadata = metadata


def load_diary_entries():
    diary_dir = Path("data/diaries")
    entries = []

    for file in diary_dir.glob("*.txt"):
        try:
            date = datetime.strptime(file.stem, "%Y-%m-%d").date()
        except ValueError:
            continue

        text = file.read_text(encoding="utf-8").strip()

        entries.append(
            DiaryEntry(
                date=date,
                text=text,
                metadata={"filename": file.name},
            )
        )

    return entries
