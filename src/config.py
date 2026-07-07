import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GUARDRAIL_TOPIC = os.getenv("SYSTEM_GUARDRAIL_TOPIC", "Company Confidential Strategy")

    @classmethod
    def validate(cls):
        if not cls.OPENAI_API_KEY:
            raise ValueError("CRITICAL: OPENAI_API_KEY is missing from environment.")