import os
import chromadb # 패키지 이름 확인

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from .core import settings

# 1. Chroma_client
def get_chroma_client():
    # 'chroma'가 아니라 'chromadb'입니다. 
    # 보통 최신 버전은 HttpClient (대문자 C)를 사용합니다.
    return chromadb.HttpClient(
        host=settings.chroma_host, # settings에 정의된 이름과 맞추세요
        port=int(settings.chroma_port)
    )

# 2. Vector_store
def save_to_chroma(chunks, collection_name):
    # API 키를 settings에서 가져오도록 추가하는 것이 안전합니다.
    embeddings = OpenAIEmbeddings(
        api_key=settings.openai_api_key,
        model=settings.embedding_model_name
    )

    vector_store = Chroma(
        client=get_chroma_client(),
        collection_name=collection_name,
        embedding_function=embeddings # 'b' 하나 제거 (embedding_function)
    )

    vector_store.add_documents(chunks)
    return True