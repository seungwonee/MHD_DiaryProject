from vector_store.chroma_store import get_chroma


def search_diaries(query: str, k: int = 5):

    db = get_chroma()

    # 점수 기반 필터링
    # 1. similarity search (score 포함)
    results = db.similarity_search_with_score(
        query=query,
        k=10  # 넉넉하게 가져온 뒤 필터링
    )

    if not results:
        print("❌ 검색 결과 없음")
        return []

    # 2. 점수 기준 정렬 (낮을수록 유사)
    results.sort(key=lambda x: x[1])

    # 3. 동적 threshold 계산
    scores = [score for _, score in results]
    avg_score = sum(scores) / len(scores)
    threshold = avg_score * 1.2   # 완만한 필터링

    filtered = [
        (doc, score)
        for doc, score in results
        if score <= threshold
    ]

    # 4. 최소 결과 보장
    if len(filtered) < k:
        filtered = results[:k]

    # 5. 결과 출력
    final_results = []
    for doc, score in filtered[:k]:
        final_results.append({
            "content": doc.page_content,
            "score": score,
            "date": doc.metadata.get("date", ""),
            "filename": doc.metadata.get("filename", "")
        })

    return final_results
