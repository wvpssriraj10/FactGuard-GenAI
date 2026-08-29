import os
from tavily import TavilyClient
from langchain_openai import ChatOpenAI
from models.schemas import AtomicClaim, VerificationVerdict

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def verify_single_claim(claim_obj: AtomicClaim) -> VerificationVerdict:
    # 1. Live Web Search
    search_res = tavily.search(query=claim_obj.claim, max_results=3)
    snippets = "\n".join([f"- {r['content']} (Source: {r['url']})" for r in search_res['results']])
    urls = [r['url'] for r in search_res['results']]

    # 2. LLM Verification
    prompt = f"""
    Atomic Claim: "{claim_obj.claim}"
    
    Search Context:
    {snippets}
    
    Evaluate if the claim is Supported, Contradicted, or Unverifiable based solely on the search context.
    """
    structured_eval = llm.with_structured_output(VerificationVerdict)
    verdict = structured_eval.invoke(prompt)
    verdict.claim_id = claim_obj.id
    verdict.claim = claim_obj.claim
    verdict.sources = urls
    return verdict