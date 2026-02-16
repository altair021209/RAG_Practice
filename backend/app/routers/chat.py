from fastapi import APIRouter
from app.schemas import ChatResponse, ChatRequest
from app.settings import get_llm, make_retriever
from app.chain import make_rag_chain

router = APIRouter(tags=['chat'])

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    retriever = make_retriever(collection_name=request.collection_name)
    llm = get_llm()

    rag_chain = make_rag_chain(retriever, llm)
    response_text = rag_chain.invoke(request.message)

    return ChatResponse(
        answer=response_text,
        collection_name = request.collection_name
    )



    

