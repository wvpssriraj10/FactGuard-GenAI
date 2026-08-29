from langchain_openai import ChatOpenAI
from models.schemas import ClaimList

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def extract_claims(text: str) -> ClaimList:
    structured_llm = llm.with_structured_output(ClaimList)
    prompt = f"""
    Analyze the following text and break it down into a list of independent, atomic factual claims. 
    Each claim must contain only one specific assertion. Do not alter the core facts.
    
    Text:
    {text}
    """
    return structured_llm.invoke(prompt)