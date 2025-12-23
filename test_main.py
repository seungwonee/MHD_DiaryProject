# main.py
from rag.rag_query import search_diary
from pipeline.diary_service import add_diary_entry
from services.food_service import recommend_food_from_diary
from services.schedule_service import (
    get_recent_schedules,
    get_schedules_by_date,
    search_schedules_by_keyword
)

# (main 내용은 이전 메시지에서 제공한 버전 사용)



def run():
    while True:
        print("\n=== 일기 기반 비서 (Full RAG + 일정/추천 시스템) ===")
        print("1. 키워드로 일기 검색 (Chroma RAG)")
        print("2. 일기 추가")
        print("3. 최근 7일 식사 기록 기반 음식 추천")
        print("4. 최근 2주 일기 기반 일정 요약 보기")
        print("5. 특정 날짜 일정 검색")
        print("6. 일정 키워드 검색")
        print("q. 종료")
        cmd = input("선택: ").strip()

        # ===========================================
        # 1. RAG 기반 일기 검색
        # ===========================================
        if cmd == "1":
            query = input("\n검색어를 입력하세요: ").strip()
            results = search_diary(query)

            print("\n🔍 [검색 결과]")
            if not results:
                print("관련 일기 없음.")
            else:
                for r in results:
                    print("\n---")
                    print(r["text"])
                    print("meta:", r["metadata"])
            print()

        # ===========================================
        # 2. 일기 추가
        # ===========================================
        elif cmd == "2":
            text = input("\n일기 내용을 입력하세요: ").strip()
            print(add_diary_entry(text))

        # ===========================================
        # 3. 최근 7일 식사 기반 음식 추천
        # ===========================================
        elif cmd == "3":
            print("\n🍽️ 최근 7일 식사 기록 기반 추천 음식:")
            recs = recommend_food_from_diary()
            for r in recs:
                print(" -", r)

        # ===========================================
        # 4. 최근 2주 일기 기반 일정 요약
        # ===========================================
        elif cmd == "4":
            print("\n📅 최근 2주 일정 요약:")
            schedules = get_recent_schedules()
            if not schedules:
                print("일정 없음.")
            else:
                for s in schedules:
                    print(f"- {s['date']} : {s['text']}")

        # ===========================================
        # 5. 특정 날짜 일정 검색
        # ===========================================
        elif cmd == "5":
            date = input("\n날짜 입력 (YYYY-MM-DD): ").strip()
            schedules = get_schedules_by_date(date)

            if not schedules:
                print("해당 날짜 일정 없음.")
            else:
                print(f"\n📅 {date} 일정:")
                for s in schedules:
                    print(" -", s)

        # ===========================================
        # 6. 일정 키워드 검색
        # ===========================================
        elif cmd == "6":
            keyword = input("\n검색할 키워드: ").strip()
            schedules = search_schedules_by_keyword(keyword)

            if not schedules:
                print("관련 일정 없음.")
            else:
                print("\n📌 일정 검색 결과:")
                for s in schedules:
                    print(f"- {s['date']} : {s['text']}")

        # ===========================================
        # 종료
        # ===========================================
        elif cmd == "q":
            print("종료합니다.")
            break

        else:
            print("잘못된 입력입니다.")


if __name__ == "__main__":
    run()
