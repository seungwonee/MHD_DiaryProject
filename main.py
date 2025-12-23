from pipeline.rag_ingest import ingest_diaries_to_chroma
from pipeline.rag_query import search_diaries


def main():
    while True:
        print("\n===== 📔 Diary RAG System =====")
        print("1️⃣ : 일기 임베딩")
        print("2️⃣ : 일기 검색")
        print("q️: 종료")
        print("==============================")

        choice = input("번호를 선택하세요: ").strip()

        # 종료
        if choice.lower() == "q":
            print("👋 프로그램을 종료합니다.")
            break

        # 1️⃣ 임베딩
        elif choice == "1":
            ingest_diaries_to_chroma()

        # 2️⃣ 검색
        elif choice == "2":
            query = input("\n🔍 검색할 내용을 입력하세요: ").strip()

            if not query:
                print("❌ 검색어를 입력하세요.")
                continue

            results = search_diaries(query)

            if not results:
                print("❌ 검색 결과가 없습니다.")
                continue

            print("\n===== 🔎 검색 결과 =====")
            for i, r in enumerate(results, start=1):
                print(f"\n[{i}] 📄 파일: {r['filename']}")
                print(f"📅 날짜: {r['date']}")
                print(f"📊 유사도 점수: {r['score']:.4f}")
                print("📝 내용:")
                print(r["content"])

        else:
            print("❌ 올바른 번호를 입력하세요.")


if __name__ == "__main__":
    main()
