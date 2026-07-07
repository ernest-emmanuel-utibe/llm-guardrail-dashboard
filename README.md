# Enterprise LLM Proxy Gateway & Security Guardrail Dashboard

A production-ready security middleware proxy designed to catch corporate data leaks and malicious prompt injections before they reach upstream LLM APIs. Built for organizations handling sensitive text data, this architecture introduces a robust protection filter paired with a high-fidelity monitoring dashboard.

## ✨ Features
1. **PII Sanitizer Middleware**: Regex-driven automatic scrubbing of user phone records and emails.
2. **Structural Input Guardrail**: Active heuristics check for context-manipulation and prompt-injection threat strings.
3. **Observability Metrics Analytics Engine**: Tracks cumulative tokens consumed, real-time query latency distributions, and precise infrastructural API spend.
4. **Interactive Administration UX**: A clean user workspace built on Streamlit for live testing and threat history display.

## 🚀 Native Local Deployment

1. Set up dependencies:
   ```bash
   cp .env.example .env
   # Add your OPENAI_API_KEY inside the configured environment file
Activate virtual workspace and run:

Bash
python3 -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/dashboard.py
🐳 Container Setup (Docker)
Ensure your host machine has Docker running, then cleanly spin up the service layer:

Bash
docker-compose up --build
Navigate to your active browser endpoint at: http://localhost:8501

🧪 Technology Framework Matrix
Interface Layout Matrix: Streamlit UI

Target Language Engine: Python 3.11

API Architecture Integration: OpenAI Python SDK

Data Engineering Structures: Pandas (Local buffering and CSV streaming serialization)