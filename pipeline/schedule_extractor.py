from pipeline.rag_search import search_diaries
from llm.llm_manager import LLMManager
import json

def extract_schedules(query="약속 일정"):
    docs = search_diaries(query)
    llm = LLMManager.get_extractor()
    schedules = []

    for d in docs:
        prompt = f"""
다음 일기에서 일정 관련 문장만 JSON으로 추출하세요.

{d["text"]}
"""
        resp = llm.create_chat_completion(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=1024,
        )
        try:
            schedules.extend(json.loads(resp["choices"][0]["message"]["content"]))
        except:
            pass

    return schedules
