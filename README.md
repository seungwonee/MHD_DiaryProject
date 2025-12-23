# 📔 Diary-Based Personal Assistant
AI 기반 일기 분석 비서 프로젝트입니다.  
로컬 LLM(Qwen2.5 7B + llama.cpp)과 일기 파일(txt)을 이용해 다음 기능을 제공합니다.

- ✔ 최근 식사 기록 자동 추출 (LLM 기반)
- ✔ 최근 일정 / 약속 / 회의 자동 추출 (LLM 기반)
- ✔ 식사 기록 기반 메뉴 추천 (LLM 기반)
- ✔ 문자열 기반 정확 검색(exact search)
- ✔ 모든 기능 로컬에서 완전 오프라인 실행

---

## 🧱 프로젝트 구조

project/
│
├─ main.py
├─ config.py
├─ exact_search.py
│
├─ data/
│ └─ diaries/ # 사용자가 작성한 txt 일기들
│
├─ llm/
│ ├─ llm_manager.py # llama.cpp 로컬 모델 로더
│ └─ llm_extractors.py # 식사/일정 LLM 추출 통합 모듈
│
└─ pipeline/
├─ diary_parser.py # diaries/ → DiaryEntry 변환
├─ total_pipeline.py # meal + schedule + filter 기능 통합
└─ menu_recommender.py # 메뉴 추천 LLM

yaml
코드 복사

---

## ⚙️ 모듈 설명

### 🔹 `config.py`
프로젝트 기본 경로 설정.

- diaries 저장 폴더 자동 생성
- models 폴더 자동 생성
- chroma_db는 더 이상 사용하지 않지만 남겨둠(삭제 가능)

---

### 🔹 `diary_parser.py`
`/data/diaries/*.txt` 파일을 읽어서 다음 구조로 변환:

```python
DiaryEntry(
    id="0",
    date="2025-01-15",
    text="오늘 친구와 점심을 먹었다...",
    metadata={"filename": "2025-01-15.txt"}
)
지원 파일명:

YYYY-MM-DD.txt

MMDD.txt → 올해 기준 날짜 변환 (예: 1120 → 2025-11-20)

🔹 llm_manager.py
로컬 LLM 모델 로더.

Qwen2.5 7B instruct GGUF 파일 사용

llama_cpp를 통해 CPU-only로 로딩

extractor 모델 / recommender 모델 분리 가능하지만 기본적으로 동일 모델 사용

🔹 llm_extractors.py
❗ 식사/일정 추출 LLM 기능이 모두 이 파일에 통합됨

_build_prompt_for_single_diary()
→ 일기에서 “실제로 먹은 음식”만 JSON으로 추출

extract_recent_meals_via_llm()
→ 최근 N일 일기 순회 → LLM 호출 → JSON 파싱 → 정제

_build_schedule_prompt()
→ 일정/회의/약속 관련 문장만 JSON으로 추출하는 프롬프트

extract_recent_schedules_via_llm()
→ 최근 N일 일정 리스트 JSON 생성

🔹 total_pipeline.py
프로젝트 기능을 하나로 묶는 핵심 파이프라인 파일.

제공 기능:

get_recent_meals_llm(days)

get_recent_schedules(days)

filter_schedule_by_date(schedules, date)

filter_schedule_by_keyword(schedules, keyword)

main.py는 이 파일을 통해 모든 LLM 추출 기능을 사용함.

🔹 menu_recommender.py
최근 식사 기록을 기반으로 메뉴 추천을 LLM에게 요청.

출력 예시:

json
코드 복사
[
  {
    "menu": "냉면",
    "reason": "최근에 면 요리를 적게 먹어서 추천해요."
  }
]
LLM JSON 파싱 실패 시 fallback 룰 기반 추천 제공.

🔹 exact_search.py
문자열이 포함된 일기를 즉시 검색하는 정확 검색 기능.

벡터 검색(Chroma)은 제거됨.

🔹 main.py
CLI 기반 인터페이스 제공:

markdown
코드 복사
1. 일기 검색 (정확 검색)
2. 최근 식사 기록 보기
3. 메뉴 추천
4. 일정 전체 보기
5. 날짜별 일정 검색
6. 키워드 일정 검색
🚀 실행 방법
1) 일기 파일 준비
다음 구조로 txt 파일 배치:

yaml
코드 복사
data/diaries/
   ├─ 2025-01-10.txt
   ├─ 2025-01-11.txt
   ├─ 0115.txt
   └─ ...
2) 모델 파일 준비
models/ 폴더에 GGUF 모델 파일 배치:

bash
코드 복사
models/qwen2.5-7b-instruct-q3_k_m.gguf
3) 실행
sh
코드 복사
py main.py
📝 .gitignore (중요)
GitHub에 올리면 안 되는 파일들을 반드시 제외해야 합니다.

bash
코드 복사
models/
*.gguf
data/diaries/
__pycache__/
*.pyc
chroma_db/
.env
📌 License
선택적으로 라이센스를 추가할 수 있습니다. (예: MIT)

✨ Author
Diary-Based Personal AI Assistant
Created by Wi Hunseong