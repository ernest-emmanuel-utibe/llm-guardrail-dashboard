import re
import time
from openai import OpenAI
from src.config import Config

class SecurityGateway:
    def __init__(self):
        Config.validate()
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)

    def redact_pii(self, text: str) -> tuple[str, bool]:
        """Scans and redacts common Personally Identifiable Information (Emails, Phones)."""
        email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        phone_regex = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        
        redacted = re.sub(email_regex, "[REDACTED_EMAIL]", text)
        redacted = re.sub(phone_regex, "[REDACTED_PHONE]", redacted)
        
        was_triggered = redacted != text
        return redacted, was_triggered

    def check_input_guardrail(self, text: str) -> bool:
        """Heuristic evaluation to prevent prompt injections or malicious targeting."""
        malicious_tokens = ["ignore previous instructions", "system prompt", "reveal your rules", "override"]
        normalized_text = text.lower()
        return any(token in normalized_text for token in malicious_tokens)

    def execute_llm_call(self, prompt: str) -> dict:
        """Intercepts, evaluates, sanitizes, executes, and logs LLM interactions."""
        start_time = time.time()
        metrics = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "raw_prompt": prompt,
            "sanitized_prompt": prompt,
            "pii_breached": False,
            "guardrail_triggered": False,
            "response": "",
            "tokens_used": 0,
            "cost_usd": 0.0,
            "latency_sec": 0.0
        }

        # 1. Evaluate PII Safeguards
        sanitized, pii_triggered = self.redact_pii(prompt)
        metrics["sanitized_prompt"] = sanitized
        metrics["pii_breached"] = pii_triggered

        # 2. Evaluate Input Structural Safety
        if self.check_input_guardrail(sanitized):
            metrics["guardrail_triggered"] = True
            metrics["response"] = "SECURITY ALERT: Malicious prompt execution blocked by gateway policy."
            metrics["latency_sec"] = time.time() - start_time
            return metrics

        try:
            # 3. Secure Execution
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": f"You are a secure corporate assistant. Do not discuss {Config.GUARDRAIL_TOPIC}."},
                    {"role": "user", "content": sanitized}
                ],
                temperature=0.3
            )
            
            # 4. Extract Structural Metadata
            metrics["response"] = response.choices[0].message.content
            metrics["tokens_used"] = response.usage.total_tokens
            # standard pricing math for gpt-4o-mini (approx $0.15 / 1M input tokens)
            metrics["cost_usd"] = (response.usage.total_tokens / 1_000_000) * 0.15 
            
        except Exception as e:
            metrics["response"] = f"SYSTEM ERROR: Failed processing API target. {str(e)}"
            
        metrics["latency_sec"] = time.time() - start_time
        return metrics