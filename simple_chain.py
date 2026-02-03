from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


def run_simple_chain() -> None:
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是一个简洁的助理。"),
            ("human", "用一句话解释 LangChain 的用途。"),
        ]
    )

    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    chain = prompt | model | StrOutputParser()

    result = chain.invoke({})
    print(result)
