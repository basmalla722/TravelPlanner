"""
test_chain.py — Tests for chain.py and prompts.py (Member 4).

Usage
-----
    python test_chain.py          # requires GOOGLE_API_KEY in .env
    pytest test_chain.py -v       # same, via pytest
"""

from __future__ import annotations

import sys
import os

# Ensure project root is on the path when invoked directly
sys.path.insert(0, os.path.dirname(__file__))

from models import TripRequest
from chain import generate_itinerary, _strip_markdown_fences
from prompts import SYSTEM_PROMPT, HUMAN_PROMPT


# ── Sample trip ─────────────────────────────────────────────────────
SAMPLE_TRIP = TripRequest(
    destination="Cairo, Egypt",
    days=3,
    budget=5000.0,
    interests="history, local food, photography",
    email="test@example.com",
)


# ── Unit tests (no API key needed) ─────────────────────────────────

def test_strip_markdown_fences() -> None:
    """Verify _strip_markdown_fences works."""
    raw = "```html\n<h2>Trip</h2>\n```"
    assert _strip_markdown_fences(raw) == "<h2>Trip</h2>"

    raw2 = "```\n<p>hello</p>\n```"
    assert _strip_markdown_fences(raw2) == "<p>hello</p>"

    # Already clean — no change
    clean = "<h2>Trip</h2>"
    assert _strip_markdown_fences(clean) == clean
    print("✅ test_strip_markdown_fences PASSED")


def test_prompts_have_placeholders() -> None:
    """Verify prompt templates contain the expected placeholders."""
    assert "{destination}" in HUMAN_PROMPT
    assert "{days}" in HUMAN_PROMPT
    assert "{budget}" in HUMAN_PROMPT
    assert "{interests}" in HUMAN_PROMPT
    assert len(SYSTEM_PROMPT) > 100, "System prompt seems too short"
    print("✅ test_prompts_have_placeholders PASSED")


# ── Integration test (requires GOOGLE_API_KEY) ─────────────────────

def test_generate_itinerary() -> None:
    """Call Gemini and verify the result is non-empty HTML."""
    html = generate_itinerary(SAMPLE_TRIP)

    # Basic sanity checks
    assert isinstance(html, str), "Result must be a string"
    assert len(html) > 100, f"Itinerary too short ({len(html)} chars)"

    # Must contain at least one HTML tag
    assert "<" in html and ">" in html, "Result does not look like HTML"

    # Must NOT contain markdown code fences
    assert "```" not in html, "Markdown fences leaked into HTML output"

    print("\n✅ test_generate_itinerary PASSED")
    print(f"   HTML length : {len(html):,} chars")
    print(f"\n── First 500 chars of HTML ──\n{html[:500]}")


if __name__ == "__main__":
    print("=" * 60)
    print("TravelPlanner — chain.py & prompts.py tests (Member 4)")
    print("=" * 60)

    # Offline tests (always run)
    test_strip_markdown_fences()
    test_prompts_have_placeholders()

    # Live API test (requires GOOGLE_API_KEY in .env)
    test_generate_itinerary()

    print("\n🎉 All tests passed!")
