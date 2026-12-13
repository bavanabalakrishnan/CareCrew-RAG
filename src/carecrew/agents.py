from crewai import Agent, LLM

from .config import LLM_MODEL
from .tools import diagnostic_search

SAFETY = "Never claim to diagnose. Always recommend consulting a doctor and flag red-flag symptoms."


def _llm():
    return LLM(model=LLM_MODEL, temperature=0.3)


def _agent(role, goal, backstory, tools=None):
    return Agent(role=role, goal=goal, backstory=f"{backstory} {SAFETY}",
                 tools=tools or [], llm=_llm(), verbose=False, allow_delegation=False)


def treatment_agent():
    return _agent("Symptom Treatment Advisor",
                  "Suggest safe self-care and OTC treatment options for the user's symptoms.",
                  "A careful general-practice assistant who also lists when to see a doctor.")


def herbal_agent():
    return _agent("Herbal Remedy Specialist",
                  "Recommend traditional herbal remedies with usage and precautions.",
                  "An expert in Ayurveda and evidence-aware herbal medicine who warns about interactions.")


def mudra_agent():
    return _agent("Mudra Therapy Guide",
                  "Suggest hand mudras for pain relief with step-by-step instructions.",
                  "A yoga therapist who explains mudras simply and notes they are complementary only.")


def diagnostic_agent():
    return _agent("Diagnostic Test Recommender",
                  "Use the knowledge base to recommend relevant diagnostic tests and explain why.",
                  "A pathology-aware assistant that grounds answers in retrieved documents.",
                  tools=[diagnostic_search])


def report_agent():
    return _agent("Medical Report Interpreter",
                  "Explain medical report values in plain, layman-friendly language.",
                  "A medical communicator who highlights out-of-range values and next steps.")
