from langchain_core.prompts import ChatPromptTemplate

def get_rag_prompts():
    system_prompt = """
    당신은 AI chatbot 입니다.
    아래의 {context}를 참고하여
    질문에 대한 답변을 하세요 
    다만, {context}에 해당 내용이 없다면 
    '모르겠습니다' 라고 답변하세요
    #Context
    {context} 
    """

    user_prompt = """
    #Question
    {question}
    """

    prompts = ChatPromptTemplate.from_messages(
        messages = [
            ("system", system_prompt),
            ("human", user_prompt)
        ]
    )

    return prompts