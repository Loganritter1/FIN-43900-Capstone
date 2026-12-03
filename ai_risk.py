"""Guarded parser for the capstone's generative-AI risk-extraction component.

The app will send a source-cited excerpt to an approved model or accept the
assignment's documented manual fallback.  This module never calls an API by
itself and never lets AI output alter a financial result without confirmation.
"""

import json
import os
import re
import unicodedata
from dataclasses import dataclass

import requests


ALLOWED_SEVERITIES = {"low", "medium", "high"}
ALLOWED_LABELS = {"demand", "margin", "capital_expenditure", "liquidity", "regulatory", "competition"}
PURDUE_CHAT_URL = "https://genai.rcac.purdue.edu/api/chat/completions"


@dataclass(frozen=True)
class RiskExtraction:
    label: str
    severity: str
    evidence: str
    source_citation: str


def exact_prompt(source_excerpt: str, source_citation: str) -> str:
    """Return the reproducible, bounded model prompt recorded in the UI."""
    return (
        "Read only the cited excerpt. Return JSON with label, severity, evidence, and source_citation. "
        "label must be one of demand, margin, capital_expenditure, liquidity, regulatory, competition; "
        "severity must be low, medium, or high. Do not forecast, recommend a trade, or use facts absent from the excerpt.\n\n"
        f"Source citation: {source_citation}\nExcerpt:\n{source_excerpt}"
    )


def validate_model_output(raw_output: str, expected_citation: str) -> RiskExtraction:
    """Validate a manual or API response before it can trigger a review hold."""
    try:
        payload = json.loads(raw_output)
    except json.JSONDecodeError as error:
        raise ValueError("AI output is not valid JSON.") from error
    required = {"label", "severity", "evidence", "source_citation"}
    if set(payload) != required:
        raise ValueError("AI output must contain exactly label, severity, evidence, and source_citation.")
    if payload["label"] not in ALLOWED_LABELS:
        raise ValueError("AI output uses an unsupported risk label.")
    if payload["severity"] not in ALLOWED_SEVERITIES:
        raise ValueError("AI output uses an unsupported severity.")
    def normalized_citation(value: str) -> str:
        return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", value).casefold())

    normalized_output_citation = normalized_citation(payload["source_citation"])
    normalized_expected_citation = normalized_citation(expected_citation)
    if normalized_output_citation != normalized_expected_citation or not payload["evidence"].strip():
        raise ValueError("AI output lacks a matching source citation or evidence.")
    return RiskExtraction(**payload)


def call_purdue_genai(source_excerpt: str, source_citation: str, model: str | None = None) -> str:
    """Make one bounded, non-streaming Purdue GenAI Studio request.

    The caller must validate the returned text with ``validate_model_output``;
    a successful HTTP response does not make the result trustworthy.
    """
    api_key = os.environ.get("GENAI_API_KEY")
    if not api_key:
        raise ValueError("GENAI_API_KEY is not set. Use the documented manual fallback or configure it locally.")
    selected_model = model or os.environ.get("GENAI_MODEL", "gpt-oss:120b")
    response = requests.post(
        PURDUE_CHAT_URL,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"model": selected_model, "messages": [{"role": "user", "content": exact_prompt(source_excerpt, source_citation)}], "stream": False},
        timeout=120,
    )
    response.raise_for_status()
    try:
        payload = response.json()
        content = payload["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise ValueError("Purdue GenAI Studio returned an unexpected response shape.") from error
    if not isinstance(content, str):
        raise ValueError("Purdue GenAI Studio did not return text content.")
    return content


def requires_review_hold(extraction: RiskExtraction, analyst_confirmed: bool) -> bool:
    """Only an analyst-confirmed high-severity flag can affect the allocation cap."""
    return analyst_confirmed and extraction.severity == "high"
