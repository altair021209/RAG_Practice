import os
import shutil

from fastapi import APIRouter, UploadFile, HTTPException
from langchain_community.document_loaders import PDFPlumberLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.schemas import UploadResponse
from app.vector_store import get_chroma_client, save_to_chroma 
from app.settings import get_splitters
from fastapi import Form

router = APIRouter(prefix="/documents", tags=['documents'])


@router.post("/upload", response_model=UploadResponse)
async def upload(file: UploadFile, collection_name: str = Form(...)):
    upload_dir = '/tmp/temp_uploads' # 도커 환경에서 더 안전한 경로
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, file.filename)

    try:
        # 파일 저장
        with open(file_path, 'wb') as buffer:
            shutil.copyfileobj(file.file, buffer)

        # PDF 로드
        loader = PDFPlumberLoader(file_path)
        pdf_data = loader.load()

        # 텍스트 분할 (변수명을 chunks로 통일하면 가독성이 좋습니다)
        splitter = get_splitters()
        chunks = splitter.split_documents(pdf_data)

        # DB 저장 (인자 구성을 vector_store.py와 꼭 맞추세요!)
        save_to_chroma(chunks, collection_name)

        return UploadResponse(
            collection_name=collection_name,
            file_name=file.filename,
            chunks_indexed=len(chunks) # 위 변수명과 일치
        )

    except Exception as e:
        # 에러 발생 시 로그를 남기고 클라이언트에 알림
        print(f"Error during upload: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    finally:
        # 성공하든 실패하든 임시 파일은 삭제
        if os.path.exists(file_path):
            os.remove(file_path)