from pipeline.diary_parser import load_diary_entries
from vector_store.chroma_store import get_chroma

from langchain_text_splitters import RecursiveCharacterTextSplitter
from tqdm import tqdm


def ingest_diaries_to_chroma():
    print("1️⃣ 일기 임베딩 시작")

    # 1. 일기 로드
    entries = load_diary_entries()
    if not entries:
        print("❌ 일기 데이터가 없습니다.")
        return

    # 2. 텍스트 분할기
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    texts = []
    metadatas = []
    ids = []

    # 3. 일기 → chunk 변환
    for entry in tqdm(entries, desc="📄 일기 처리 중"):
        docs = splitter.split_text(entry.text)

        filename = entry.metadata.get("filename", "unknown")
        date = entry.date.isoformat() if entry.date else ""

        for i, doc in enumerate(docs):
            texts.append(doc)
            metadatas.append({
                "date": date,
                "filename": filename,
            })
            ids.append(f"{filename}_{i}")

    # 4. Chroma 저장
    db = get_chroma()
    db.add_texts(
        texts=texts,
        metadatas=metadatas,
        ids=ids
    )

    print(f"✅ {len(texts)}개 chunk 저장 완료")
