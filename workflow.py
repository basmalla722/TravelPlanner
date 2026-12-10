from processing import process_trip_data
from chain import generate_itinerary
from text_utils import html_to_text
from sheets_service import append_trip
from erp_service import save_trip_to_erpnext, count_previous_trips
from email_service import send_itinerary_email
from logger import logger


def _run_step(name, warnings, func, *args):
    """Run a non-critical step: log a failure and carry on."""
    try:
        func(*args)
        logger.info("%s: ok", name)
    except Exception:
        logger.exception("%s: failed", name)
        warnings.append(f"{name} failed")


def run_workflow(form_data):
    trip = process_trip_data(form_data)

    try:
        html = generate_itinerary(trip)
        if not html or not html.strip():
            raise ValueError("AI itinerary is empty")
    except Exception:
        logger.exception("Itinerary generation: failed")
        raise

    plain_text = html_to_text(html)
    warnings = []

    # Ask before saving, so the new trip is not counted
    previous_trips = None
    try:
        previous_trips = count_previous_trips(trip.destination)
    except Exception:
        logger.exception("ERPNext lookup: failed")

    _run_step("Google Sheets save", warnings, append_trip, trip, plain_text)
    _run_step("ERPNext save", warnings, save_trip_to_erpnext, trip, plain_text)
    _run_step("Email", warnings, send_itinerary_email, trip.email, html)

    return {
        "html": html,
        "plain_text": plain_text,
        "email": trip.email,
        "warnings": warnings,
        "previous_trips": previous_trips,
    }