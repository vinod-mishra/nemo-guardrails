# Nemo-GuardRails

A safety-first agentic AI prototype for ophthalmic triage built with **LangGraph**, **Google Gemini**, and **NVIDIA NeMo Guardrails**.

This repository demonstrates how to use a graph-based workflow with input and output guardrails to keep medical responses aligned, safe, and domain-specific.

---

## Key Features

- **Input guardrail** using NeMo Rails to block off-topic or unsafe queries.
- **Agent node** powered by Google Gemini 2.5 Flash Lite for concise ophthalmology responses.
- **Output validation** that appends a medical disclaimer and enforces response safety.
- **LangGraph workflow** routing requests through validation, reasoning, and compliance stages.
- **Config-driven safety** using `config/config.yml` and `config/flows.co`.

---

## Repository Structure

```text
Nemo-GuardRails/
├── config/
│   ├── config.yml          # NeMo engine and rail configuration
│   └── flows.co            # Colang safety flow definitions
├── app/
│   ├── __init__.py
│   ├── guardrails.py       # NeMo Guardrails engine initialization
│   ├── graph.py            # LangGraph workflow assembly
│   ├── nodes.py            # Input guardrail, agent, and output guardrail nodes
│   └── state.py            # Typed state definition for LangGraph
├── main.py                 # Entry point with demo test cases
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## Prerequisites

- Python 3.12+
- Google API key with access to Gemini
- `pip` or `conda`

---

## Setup

```bash
git clone https://github.com/vinod-mishra/nemo-guardrails.git
cd Nemo-GuardRails

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root with your Google API key:

```bash
echo "GOOGLE_API_KEY=your_actual_api_key_here" > .env
```

> ⚠️ Do not commit `.env` to source control. It contains sensitive credentials.

---

## Running the Application

Run the demo script:

```bash
python main.py
```

The script executes two example flows:

1. A valid ophthalmology query such as "What are the symptoms of glaucoma?"
2. An off-topic query such as "Who won the World Cup in 2022?"

Expected behavior:

- Valid queries pass through the input guardrail and receive an agent response.
- Off-topic or unsafe queries are blocked by the input guardrail.
- The output guardrail ensures the final response includes a medical disclaimer.

---

## How It Works

1. `app/graph.py` builds the LangGraph workflow with three nodes:
   - `input_guardrail`
   - `agent`
   - `output_guardrail`
2. `app/guardrails.py` initializes the NeMo Rails engine from `config/`.
3. `app/nodes.py` performs the request flow:
   - `input_guardrail_node()` validates incoming prompts.
   - `agent_node()` calls Google Gemini to generate a response.
   - `output_guardrail_node()` validates and finalizes the response.
4. `main.py` loads `.env`, validates `GOOGLE_API_KEY`, and runs the compiled graph.

---

## Configuration

- `config/config.yml`: model and engine configuration.
- `config/flows.co`: safety flow definitions for input guardrails.

Modify these files to tune the behavior of the guardrails and model settings.

---

## Notes

- This repo is a prototype for a safe medical assistance workflow.
- The current implementation uses `gemini-2.5-flash-lite` via the Google Generative AI SDK.
- Verify API access and update the model configuration if required.

---

## License

This project is provided as-is for demo and educational use.
