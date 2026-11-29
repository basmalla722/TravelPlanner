"""
chain.py — LangChain + Google Gemini itinerary generation.

Exposes `generate_itinerary(trip: TripRequest) -> str` which is the
single entry-point consumed by `workflow.py`.
"""

from __future__ import annotations

import re

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, GEMINI_MODEL, GEMINI_TEMPERATURE
from models import TripRequest
from prompts import SYSTEM_PROMPT, HUMAN_PROMPT


def _build_chain() -> ChatPromptTemplate:
    """Build the LangChain prompt → model chain."""
    if not GOOGLE_API_KEY:
        raise EnvironmentError(
            "GOOGLE_API_KEY is not set.  "
            "Copy .env.example to .env and add your Gemini API key."
        )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", HUMAN_PROMPT),
        ]
    )

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=GEMINI_TEMPERATURE,
        convert_system_message_to_human=False,
    )

    return prompt | llm            # returns a Runnable


def _strip_markdown_fences(text: str) -> str:
    """Remove any ```html … ``` wrappers the model might add despite instructions."""
    text = re.sub(r"^```(?:html)?\s*\n?", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\n?```\s*$", "", text)
    return text.strip()


def generate_itinerary(trip: TripRequest) -> str:
    """Generate an HTML travel itinerary for the given *trip*.

    Parameters
    ----------
    trip : TripRequest
        Validated trip data (destination, days, budget, interests, email).

    Returns
    -------
    str
        A self-contained HTML fragment (no <html>/<body> wrapper) ready
        for rendering in a web page or email.

    Raises
    ------
    EnvironmentError
        If `GOOGLE_API_KEY` is missing.
    RuntimeError
        If the Gemini API call fails for any reason.
    """
    chain = _build_chain()

    try:
        result = chain.invoke(
            {
                "destination": trip.destination,
                "days": trip.days,
                "budget": trip.budget,
                "interests": trip.interests,
            }
        )
    except Exception as exc:
        raise RuntimeError(
            f"Gemini API call failed: {exc}"
        ) from exc

    html: str = result.content if hasattr(result, "content") else str(result)
    
    # Handle list responses (some models return content as list of dicts)
    if isinstance(html, list):
        # Extract text from list of content blocks
        text_parts = []
        for item in html:
            if isinstance(item, dict) and 'text' in item:
                text_parts.append(item['text'])
            else:
                text_parts.append(str(item))
        html = "".join(text_parts)
    
    html = _strip_markdown_fences(html)

    if not html:
        raise RuntimeError("Gemini returned an empty itinerary.")

    return html
