from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from models.schemas import AtomicClaim, VerificationVerdict, FactualityReport
from agents.drafting_agent import generate_draft
from agents.claim_extraction_agent import extract_claims
from agents.verification_agent import verify_single_claim

class GraphState(TypedDict):
    prompt: str
    draft: str
    atomic_claims: List[AtomicClaim]
    verdicts: List[VerificationVerdict]
    report: FactualityReport

# Node 1: Drafting
def draft_node(state: GraphState):
    draft = generate_draft(state["prompt"])
    return {"draft": draft}

# Node 2: Extraction
def extraction_node(state: GraphState):
    extracted = extract_claims(state["draft"])
    return {"atomic_claims": extracted.claims}

# Node 3: Verification
def verification_node(state: GraphState):
    results = []
    for claim in state["atomic_claims"]:
        res = verify_single_claim(claim)
        results.append(res)
    
    supported_count = sum(1 for r in results if r.verdict == "Supported")
    hallucination_count = sum(1 for r in results if r.verdict == "Contradicted")
    total = len(results) if len(results) > 0 else 1
    
    score = (supported_count / total) * 100
    
    report = FactualityReport(
        prompt=state["prompt"],
        draft_response=state["draft"],
        claims=results,
        factuality_score=score,
        hallucination_count=hallucination_count
    )
    return {"verdicts": results, "report": report}

# Graph Construction
workflow = StateGraph(GraphState)
workflow.add_node("drafting", draft_node)
workflow.add_node("extraction", extraction_node)
workflow.add_node("verification", verification_node)

workflow.set_entry_point("drafting")
workflow.add_edge("drafting", "extraction")
workflow.add_edge("extraction", "verification")
workflow.add_edge("verification", END)

app = workflow.compile()