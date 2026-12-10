"""Save generated trips to ERPNext through the n8n webhook."""
import json
import urllib.request

from config import (N8N_SAVE_WEBHOOK_URL, N8N_WEBHOOK_HEADER_NAME,
                    N8N_WEBHOOK_HEADER_VALUE)
from models import TripRequest


def save_trip_to_erpnext(trip: TripRequest, plain_text: str) -> str:
    """Return the new ERPNext record name, or raise if it was not saved."""
    if not (N8N_SAVE_WEBHOOK_URL and N8N_WEBHOOK_HEADER_NAME
            and N8N_WEBHOOK_HEADER_VALUE):
        raise EnvironmentError("n8n save webhook is not configured in .env")

    payload = {
        "destination": trip.destination,
        "days": trip.days,
        "budget": trip.budget,
        "interests": trip.interests,
        "email": trip.email,
        "travel_plan": plain_text,
    }
    request = urllib.request.Request(
        N8N_SAVE_WEBHOOK_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            N8N_WEBHOOK_HEADER_NAME: N8N_WEBHOOK_HEADER_VALUE,
        },
        method="POST",
    )
    # urlopen raises on 4xx/5xx. No retry, to avoid duplicate records.
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)

    if result.get("status") != "saved":
        raise RuntimeError("n8n did not confirm the save")
    return result.get("name", "")

import os


def count_previous_trips(destination: str) -> int:
    """Ask the n8n lookup webhook how many trips have this destination."""
    request = urllib.request.Request(
        os.getenv("N8N_LOOKUP_URL"),
        data=json.dumps({"destination": destination}).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            os.getenv("N8N_LOOKUP_HEADER_NAME"): os.getenv("N8N_LOOKUP_TOKEN"),
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.load(response)["count"]   