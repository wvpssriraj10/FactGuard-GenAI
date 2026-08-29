
Readme · MD
# Agentic Cross-Verification: Real-Time Hallucination Detection
 
A multi-agent fact-checking system that catches AI hallucinations by breaking LLM responses into atomic claims and verifying each one against live web data — built on Google DeepMind's SAFE (Search-Augmented Factuality Evaluator) architecture.
 
![Status](https://img.shields.io/badge/status-in%20development-yellow)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
 
---
 
## The Problem
 
LLMs generate text that *sounds* confident regardless of whether it's true. The failure mode that matters most isn't the response that's entirely wrong — it's the response that's 90% correct with one fabricated detail buried in the middle of a sentence. Feeding source documents into the model before generation (RAG) doesn't solve this: the model can still drift from its sources mid-sentence, and there's no mechanism to catch it after the fact.
 
This project doesn't try to prevent hallucination at generation time. It verifies *after* generation, at the level of individual factual claims — so errors get caught regardless of how they entered the response.
 
## How It Works
 
The system runs a three-stage agent pipeline for every query:
 
```
User Prompt
    │
    ▼
┌─────────────────────┐
│  1. Drafting Agent  │  Generates the initial open-domain answer
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  2. Claim Extraction│  Decomposes the answer into standalone
│     Agent           │  "atomic facts" (structured JSON array)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  3. Verification    │  For each claim: generates a targeted
│     Agent           │  search query → queries live web search →
└──────────┬──────────┘  classifies as Supported / Contradicted /
           │               Unverifiable, with source links
           ▼
┌─────────────────────┐
│  Color-Coded Output │  Green = verified, Red = flagged,
│  + Confidence Score │  each claim linked to its source
└─────────────────────┘
```
 
**Why claim-level verification matters:** a single long-form answer might contain 15 factual claims. Verifying the response as a whole gives you one pass/fail judgment on a blended mix of true and false statements. Verifying at the atomic-fact level tells you *exactly which sentence* is wrong and *why* — which is what makes the output explainable rather than a black-box confidence number.
 
## Architecture
 
| Agent | Responsibility | Output |
|---|---|---|
| **Drafting Agent** | Generates the initial comprehensive answer to the user's prompt | Free-text response |
| **Claim Extraction Agent** | Parses the response, isolates standalone factual statements | Structured JSON array of atomic claims |
| **Verification Agent** | Builds a search query per claim, queries live web search, verifies claim text against retrieved sources | Per-claim verdict (Supported / Contradicted / Unverifiable) + citation links |
 
Orchestration is handled via LangGraph, with Pydantic models enforcing schema validation between agent handoffs (particularly for the claim-extraction → verification step, where malformed JSON would silently break the pipeline).
 
## Tech Stack
 
- **Orchestration:** LangChain / LangGraph
- **Language:** Python
- **Search:** Live web search API (Tavily / Google Search API)
- **Validation:** Pydantic
- **Interface:** Web UI for real-time factual breakdowns with source links
## Key Metrics
 
The system is evaluated against an ungrounded baseline LLM on three axes:
 
- **Factuality Precision (%)** — of claims flagged as Supported, how many actually are
- **Hallucination Reduction Rate (%)** — reduction in unflagged false claims vs. baseline
- **Verification Latency** — time cost of the verification pipeline per query
## Getting Started
 
### Prerequisites
 
- Python 3.10+
- API keys for your chosen LLM provider and web search provider (Tavily/Google)
### Installation
 
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
pip install -r requirements.txt
```
 
### Configuration
 
Create a `.env` file in the project root:
 
```env
OPENAI_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```
 
### Running the App
 
```bash
python app.py
```
 
Then open `http://localhost:5000` (or your configured port) in your browser.
 
## Usage
 
1. Enter an open-domain prompt in the UI.
2. The Drafting Agent generates a response.
3. The system automatically extracts and verifies each factual claim.
4. Review the color-coded breakdown — green claims are verified, red claims are flagged as contradicted or unverifiable, each with a direct citation link.
5. Check the overall Factuality Confidence Score for the response.
## Project Structure
 
```
├── agents/
│   ├── drafting_agent.py
│   ├── claim_extraction_agent.py
│   └── verification_agent.py
├── models/
│   └── schemas.py          # Pydantic models for claim/verdict structures
├── graph/
│   └── pipeline.py         # LangGraph orchestration
├── ui/
│   └── ...                 # Web interface
├── evaluation/
│   └── benchmark.py        # Baseline comparison scripts
├── requirements.txt
└── README.md
```
 
*(Adjust this section to match your actual repo layout.)*
 
## Evaluation
 
An empirical evaluation compares hallucination rates of this system's verified output against an ungrounded baseline LLM on the same prompt set, reporting Factuality Precision and Hallucination Reduction Rate as defined above.
 
## Reference
 
This project implements an architecture based on:
 
> Wei, J. et al. "Long-form Factuality in Large Language Models" (SAFE). [arXiv:2403.18802](https://arxiv.org/pdf/2403.18802)
 
## Limitations
 
- Verification quality is bounded by the search API's coverage — claims about very recent events or niche topics may be marked Unverifiable rather than Contradicted/Supported due to sparse source data.
- Verification adds latency per query proportional to the number of extracted claims (each claim requires its own search + verification pass).
- The system verifies factual grounding, not logical coherence or reasoning validity — a response can be fully "Supported" at the claim level while still drawing an unsupported conclusion from those claims.
## Author
 
**W V P S Sriraj**
CSE4050 — Generative AI, VIT-AP University
Reg. No. 23BCE8414
