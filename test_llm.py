"""Smoke test: checks that the LLM is configured correctly."""
import os

from llm import get_llm

llm = get_llm()
response = llm.invoke("Reply with exactly: LLM OK")

print(f"Provider: {os.getenv('LLM_PROVIDER')} | Model: {os.getenv('LLM_MODEL')}")
print(f"Response: {response.content}")