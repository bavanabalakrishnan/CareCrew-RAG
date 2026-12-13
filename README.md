# 🩺 CareCrew-RAG

A multi-agent web application that helps users with diverse healthcare needs. Specialised **CrewAI** agents handle:

| Agent | What it does |
|---|---|
| Symptom Treatment Advisor | Symptom-based treatment suggestions |
| Herbal Remedy Specialist | Herbal remedies with precautions |
| Mudra Therapy Guide | Mudra-based pain relief instructions |
| Diagnostic Test Recommender | Test recommendations via a **RAG-powered** chatbot (ChromaDB) |
| Medical Report Interpreter | Explains medical reports in layman-friendly terms |

> ⚠️ **Disclaimer:** For educational purposes only. Not a substitute for professional medical advice.

## Architecture

```
Streamlit UI (app.py)
      │
      ▼
run_crew(mode, input)  ──►  CrewAI Agent + Task (src/carecrew/)
                                   │
                    (diagnostic mode only)
                                   ▼
                   RAG tool ──► ChromaDB ◄── data/diagnostics/*.md
```

## Project structure

```
CareCrew-RAG/
├── app.py                  # Streamlit web app
├── requirements.txt
├── .env.example
├── data/diagnostics/       # RAG knowledge base (add your docs here)
├── scripts/ingest.py       # Build vector store
├── src/carecrew/
│   ├── agents.py           # Agent definitions
│   ├── crew.py             # Tasks + crew orchestration
│   ├── rag.py              # Chunk / embed / retrieve
│   ├── tools.py            # CrewAI tool wrapping RAG
│   └── config.py
└── tests/
```

## Setup

```bash
git clone https://github.com/<your-username>/CareCrew-RAG.git
cd CareCrew-RAG
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # add your API key
python scripts/ingest.py    # build the RAG index
streamlit run app.py
```

## Extending
- Add more `.md`/`.txt` files to `data/diagnostics/` and re-run `scripts/ingest.py`.
- Change the model via `LLM_MODEL` in `.env`.
- Add a new agent in `agents.py` and register it in `MODES` in `crew.py`.

## License
MIT
