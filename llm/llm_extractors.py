import json
from typing import List, Dict
from datetime import date, timedelta

from pipeline.diary_parser import load_diary_entries
from llm.llm_manager import LLMManager

def _build_prompt_for_single_diary(date_str: str, text: str) -> str:
    return f"""
다음은 사용자의 일기(날짜: {date_str})입니다.

[일기 시작]
{text}
[일기 끝]

이 일기에서 '실제로 먹은 음식'만 JSON 리스트로 추출하세요.

조건:
1) 실제로 먹은 음식/메뉴가 등장해야 합니다.
2) 메뉴가 명시되지 않은 문장은 제외합니다.
3) '밥이 설익었다'처럼 상태만 말하는 문장은 제외합니다.
4) 한 문장에 여러 메뉴가 있으면 각각 분리합니다.

출력 규칙:
- date는 항상 빈 문자열("")로 둡니다. (시스템이 나중에 채움)
- 반드시 JSON 리스트 형태만 출력.
- 설명 문장 금지.

예시 출력 형식:
[
  {{
    "date": "",
    "meal_type": "아침/점심/저녁/간식/기타",
    "food": "메뉴 이름",
    "raw_sentence": "원본 문장"
  }}
]
    """


def extract_recent_meals_via_llm(days: int = 7) -> List[Dict]:
    """각 일기마다 LLM을 한 번씩 호출하여 안정적으로 식사 기록을 추출."""
    entries = load_diary_entries()
    if not entries:
        return []

    today = date.today()
    cutoff = today - timedelta(days=days)

    target_entries = [e for e in entries if e.date and e.date >= cutoff]
    if not target_entries:
        return []

    llm = LLMManager.get_extractor()
    all_results = []

    for e in target_entries:
        prompt = _build_prompt_for_single_diary(
            date_str=e.date.isoformat(),
            text=e.text
        )

        resp = llm.create_chat_completion(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=2048,
        )

        content = resp["choices"][0]["message"]["content"]

        # JSON 파싱 시도
        try:
            data = json.loads(content)
            if isinstance(data, list):
                # 날짜는 나중에 채움
                all_results.extend([
                    {**item, "date": e.date.isoformat()}
                    for item in data
                ])
        except json.JSONDecodeError:
            print(f"[WARN] JSON 파싱 실패 (파일: {e.metadata.get('filename')})")
            continue

    return all_results

def _build_schedule_prompt(date_str: str, text: str) -> str:
    return f"""
다음은 사용자의 일기입니다. 날짜: {date_str}

[일기 시작]
{text}
[일기 끝]

이 일기에서 '약속/회의/미팅/스케줄/수업/발표/면접' 등
일정과 관련된 문장만 JSON으로 추출하세요.

규칙:
1) 사용자가 실제로 해야 하는 일정 or 시간/날짜가 명확한 활동만 추출합니다.
2) 추측하지 말고, 일기 속에 '약속/회의/미팅/일정/수업/발표' 등 일정 성격이 보이는 문장만 포함합니다.
3) date 항목은 항상 빈 문자열("")로 두세요. (시스템이 파일명 날짜로 채움)
4) time은 문장에서 17:00 / 7시 / 오후 3시 등 있으면 "HH:MM" 형식으로 정규화해서 넣습니다.
    - 예: 3시에 → "15:00"
    - "점심 때" 같은 모호한 시간은 ""로 둡니다.
5) event는 "회사의 미팅", "연구실 회의", "친구와 약속"처럼 짧은 제목으로 작성합니다.
6) raw_sentence에는 원본 문장을 그대로 넣으세요.
7) JSON 리스트만 출력. 설명 문장 절대 금지.

출력 형식:
[
  {{
    "date": "",
    "time": "",
    "event": "",
    "raw_sentence": ""
  }}
]
"""


def extract_recent_schedules_via_llm(days: int = 7) -> List[Dict]:
    """최근 N일 동안의 일기에서 일정들을 JSON으로 추출."""
    entries = load_diary_entries()
    if not entries:
        return []

    today = date.today()
    cutoff = today - timedelta(days=days)

    targets = [e for e in entries if e.date and e.date >= cutoff]

    llm = LLMManager.get_extractor()  # 동일한 extractor 모델 사용
    results = []

    for e in targets:
        prompt = _build_schedule_prompt(e.date.isoformat(), e.text)

        resp = llm.create_chat_completion(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=2048,
        )

        content = resp["choices"][0]["message"]["content"]

        try:
            data = json.loads(content)
            if isinstance(data, list):
                for item in data:
                    item["date"] = e.date.isoformat()  # 날짜 채움
                    results.append(item)
        except json.JSONDecodeError:
            print(f"[WARN] 일정 JSON 파싱 실패: {e.metadata.get('filename')}")
            continue

    return results
