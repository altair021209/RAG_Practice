import os
from langchain_openai import OpenAI, ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from .vector_store import get_chroma_client
from .core import settings 

def get_llm():
    return ChatOpenAI(
        api_key=settings.openai_api_key,
        model=settings.chat_model_name
    )

def make_retriever(collection_name: str, k: int = 3):
    embeddings = OpenAIEmbeddings(
        api_key=settings.openai_api_key, # 명시적으로 추가
        model=settings.embedding_model_name
    )

    # 1. Chroma 클래스를 호출하고 2. vector_store 변수에 할당합니다.
    vector_store = Chroma(
        client=get_chroma_client(),
        collection_name=collection_name,
        embedding_function=embeddings
    )

    # search_kwargs다음에 '='을 넣어주세요.
    return vector_store.as_retriever(search_kwargs={"k": k})

def get_splitters(chunk_size: int = 500, chunk_overlap: int = 50):
    return RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)