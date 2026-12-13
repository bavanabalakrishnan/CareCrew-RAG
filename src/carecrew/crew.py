from crewai import Crew, Process, Task

from . import agents as A
from .config import DISCLAIMER

# mode -> (label, agent factory, task description, expected output)
MODES = {
    "treatment": ("Symptom Treatment", A.treatment_agent,
                  "The user reports these symptoms: {input}. Suggest possible causes, self-care and OTC options, and when to seek a doctor.",
                  "Short sections: Possible causes, Self-care, OTC options, When to see a doctor."),
    "herbal": ("Herbal Remedies", A.herbal_agent,
               "Suggest herbal remedies for: {input}. Include preparation, dosage guidance, precautions and interactions.",
               "A list of remedies each with preparation and precautions."),
    "mudra": ("Mudra Pain Relief", A.mudra_agent,
              "Suggest mudras to help with this pain: {input}. Give steps, duration and precautions.",
              "2-3 mudras with step-by-step instructions and duration."),
    "diagnostic": ("Diagnostic Tests (RAG)", A.diagnostic_agent,
                   "Use the knowledge-base search tool, then recommend diagnostic tests for: {input}. Cite the source files.",
                   "Recommended tests, why each is useful, preparation, and sources."),
    "report": ("Report Interpretation", A.report_agent,
               "Interpret this medical report in simple terms. Highlight abnormal values and what they may mean:\n\n{input}",
               "Plain-language summary, abnormal findings table, and suggested next steps."),
}


def run_crew(mode: str, user_input: str) -> str:
    if mode not in MODES:
        raise ValueError(f"Unknown mode '{mode}'. Choose from {list(MODES)}")
    _, factory, desc, expected = MODES[mode]
    agent = factory()
    task = Task(description=desc.format(input=user_input), expected_output=expected, agent=agent)
    crew = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False)
    return f"{crew.kickoff().raw}\n\n> ⚠️ {DISCLAIMER}"
