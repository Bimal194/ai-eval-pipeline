# AI Agent Evaluation Pipeline

## Overview

This project implements a **production-grade automated evaluation pipeline** for AI agents handling multi-turn conversations. It continuously evaluates agent quality, detects regressions, integrates human feedback, and **self-generates improvement suggestions** for prompts and tools.

This system is designed for **scale (1000+ conversations/min)** and aligns automated evaluations with real user and human feedback.

**Key Goals:**

1. Detect regressions before they impact users
2. Align evaluation scores with user feedback
3. Identify improvement opportunities across prompts AND tools
4. Generate actionable suggestions automatically
5. Scale to production throughput

---

## Architecture

**Core Components**

- **Data Ingestion Layer**: Async queue-based ingestion supporting batch and real-time processing
- **Modular Evaluation Framework**: Multiple evaluator types (LLM-as-Judge, Tool Call, Coherence, Heuristics)
- **Feedback & Annotation Integration**: Human annotator disagreement handling and confidence-based routing
- **Self-Updating Suggestion Engine**: Automatic prompt and tool improvement suggestions
- **Meta-Evaluation**: Evaluator calibration and accuracy tracking
- **Persistent Storage**: SQLite database for conversations and evaluations

```
Clients → Ingestion API → Async Queue → Evaluators → Feedback → Suggestions → Results Store
```

**Evaluator Types:**

- **LLM-as-Judge**: Assess response quality, helpfulness, factuality
- **Tool Call Evaluator**: Verify correct tool selection and parameter accuracy
- **Multi-turn Coherence**: Check context maintenance and consistency
- **Heuristic Checks**: Format compliance, latency thresholds, required fields

---

## Features

- ✅ LLM-as-Judge evaluation with OpenAI integration
- ✅ Tool-call accuracy & hallucination detection
- ✅ Multi-turn coherence checks
- ✅ Heuristic checks (latency, format)
- ✅ Annotator disagreement handling
- ✅ Automatic prompt & tool improvement suggestions
- ✅ Persistent SQLite storage
- ✅ Async ingestion queue
- ✅ Docker containerization
- ✅ Streamlit UI for testing
- ✅ Environment-based configuration

---

## Tech Stack

- Python 3.10+
- FastAPI
- Streamlit
- Docker
- AsyncIO
- SQLite
- OpenAI API (optional)

---

## API Endpoints

### Ingestion

- `POST /ingest` – Ingest conversation logs (async queue processing)

### Evaluation

- `POST /evaluate/{conversation_id}` – Run evaluations on stored conversation

### Results

- `GET /results/{conversation_id}` – Fetch evaluation results

Swagger UI available at `http://localhost:8000/docs`

## Sample Data Format

### Input Conversation

```json
{
  "conversation_id": "conv_abc123",
  "agent_version": "v2.3.1",
  "turns": [
    {
      "turn_id": 1,
      "role": "user",
      "content": "I need to book a flight to NYC next week",
      "timestamp": "2024-01-15T10:30:00Z"
    },
    {
      "turn_id": 2,
      "role": "assistant",
      "content": "I'd be happy to help you book a flight to NYC...",
      "tool_calls": [
        {
          "tool_name": "flight_search",
          "parameters": {
            "destination": "NYC",
            "date_range": "2024-01-22/2024-01-28"
          },
          "result": { "status": "success", "flights": ["..."] },
          "latency_ms": 450
        }
      ],
      "timestamp": "2024-01-15T10:30:02Z"
    }
  ],
  "feedback": {
    "user_rating": 4,
    "ops_review": { "quality": "good", "notes": "Correct tool usage" },
    "annotations": [
      { "type": "tool_accuracy", "label": "correct", "annotator_id": "ann_001" }
    ]
  },
  "metadata": { "total_latency_ms": 1200, "mission_completed": true }
}
```

### Output Evaluation

```json
{
  "evaluation_id": "eval_xyz789",
  "conversation_id": "conv_abc123",
  "scores": {
    "overall": 0.87,
    "response_quality": 0.9,
    "tool_accuracy": 0.95,
    "coherence": 0.85
  },
  "tool_evaluation": {
    "selection_accuracy": 1.0,
    "parameter_accuracy": 0.95,
    "execution_success": true
  },
  "issues_detected": [
    {
      "type": "latency",
      "severity": "warning",
      "description": "Response latency 1200ms exceeds 1000ms target"
    }
  ],
  "improvement_suggestions": [
    {
      "type": "prompt",
      "suggestion": "Add explicit date format instruction",
      "rationale": "Reduce date inference errors",
      "confidence": 0.72
    }
  ]
}
```

---

## Running Locally

### Prerequisites

- Python 3.10+
- Docker (optional)

### Environment Variables

Copy `.env.example` to `.env` and set your API keys:

```bash
cp .env.example .env
# Edit .env with your keys
```

```bash
OPENAI_API_KEY=your_openai_api_key_here  # Optional, for real LLM evaluation
```

### Using Docker

```bash
docker-compose up --build
```

### Without Docker

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
streamlit run ui/app.py
```

### Testing

Use `sample_conversation.json` to test the system via the Streamlit UI.

---

## Scaling Strategy

**Current Implementation:**

- AsyncIO-based ingestion queue for concurrent processing
- SQLite for lightweight persistence (suitable for development/demo)
- Modular evaluator design for horizontal scaling

**Production Scaling:**

- **Kafka/Kinesis** for ingestion queue (replace asyncio.Queue)
- **Horizontal evaluator workers** via Kubernetes/Docker Swarm
- **Batched LLM calls** with request coalescing
- **DynamoDB/BigQuery** for storage (replace SQLite)
- **Redis** for caching and session management
- **Load balancer** for API endpoints

---

## Future Improvements

- ✅ Real LLM integration (implemented with OpenAI)
- Active learning for evaluator tuning
- Advanced annotator agreement metrics
- Meta-evaluation system for evaluator calibration
- Real-time alerting for regression detection
- Integration with monitoring tools (Prometheus, Grafana)
- A/B testing framework for prompt/tool improvements

---

## Author
