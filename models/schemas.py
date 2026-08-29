from pydantic import BaseModel, Field
from typing import List, Literal

class AtomicClaim(BaseModel):
    id: int
    claim: str = Field(description="A single standalone factual assertion.")

class ClaimList(BaseModel):
    claims: List[AtomicClaim]

class VerificationVerdict(BaseModel):
    claim_id: int
    claim: str
    verdict: Literal["Supported", "Contradicted", "Unverifiable"]
    explanation: str
    sources: List[str]

class FactualityReport(BaseModel):
    prompt: str
    draft_response: str
    claims: List[VerificationVerdict]
    factuality_score: float
    hallucination_count: int