# services/food_service.py

from llm.llm_extractors import extract_recent_meals_via_llm

def recommend_food_from_diary():
    meals = extract_recent_meals_via_llm()

    if not meals:
        return ["최근 7일 간 식사 기록을 찾을 수 없습니다."]

    # 단순 추천 예시
    food_names = [m["food"] for m in meals]
    unique_foods = list(set(food_names))

    return unique_foods
