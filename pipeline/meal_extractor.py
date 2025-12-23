from pipeline.rag_search import search_diaries
from llm.llm_manager import LLMManager
import json

def extract_meals(query="최근 식사 기록"):
    docs = search_diaries(query)
    llm = LLMManager.get_extractor()
    results = []

    for d in docs:
        prompt = f"""
다음 일기에서 실제 먹은 음식만 JSON으로 추출하세요.

{d["text"]}
"""
        resp = llm.create_chat_completion(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=1024,
        )
        try:
            results.extend(json.loads(resp["choices"][0]["message"]["content"]))
        except:
            pass

    return results