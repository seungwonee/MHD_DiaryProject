# exact_search.py

from pipeline.diary_parser import load_diary_entries


def exact_search(query: str):
    """
    사용자가 입력한 문자열과 일기 내용이 부분 일치하면 해당 일기를 반환하는
    정확 매칭 기반 검색.
    """
    query = query.strip()
    if not query:
        return []

    entries = load_diary_entries()
    hits = []

    for e in entries:
        if query in e.text:   # 부분 문자열 포함 여부
            hits.append({
                "id": e.id,
                "text": e.text,
                "metadata": {
                    "filename": e.metadata.get("filename"),
                    "date": e.date.isoformat() if e.date else None
                }
            })

    return hits
