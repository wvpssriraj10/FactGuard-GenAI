from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

def generate_draft(prompt: str) -> str:
    system_prompt = "You are a helpful AI assistant. Provide a detailed, comprehensive answer to the user query."
    response = llm.invoke([("system", system_prompt), ("user", prompt)])
    return response.content