from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from .prompts import get_rag_prompts

def format_docs(docs):
    return "\n\n".join([doc.page_content for doc in docs])

def make_rag_chain(retriever, llm):
    prompt = get_rag_prompts()
    output_parser = StrOutputParser()

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | output_parser
    )

    return rag_chain