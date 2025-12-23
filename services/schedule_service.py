# services/schedule_service.py

from llm.llm_extractors import extract_recent_schedules_via_llm
from datetime import datetime

def get_recent_schedules(days=14):
    return extract_recent_schedules_via_llm(days=days)

def get_schedules_by_date(date_str: str):
    all_schedules = extract_recent_schedules_via_llm(days=365)

    return [s for s in all_schedules if s["date"] == date_str]

def search_schedules_by_keyword(keyword: str):
    all_schedules = extract_recent_schedules_via_llm(days=365)

    return [s for s in all_schedules if keyword in s["event"]]
