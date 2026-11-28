from processing import process_trip_data
from chain import generate_itinerary
from text_utils import html_to_text
from sheets_service import append_trip
from email_service import send_itinerary_email

def run_workflow(form_data):
    trip = process_trip_data(form_data)

    html = generate_itinerary(trip)

    if not html or not html.strip():
        raise ValueError("AI itinerary is empty")

    plain_text = html_to_text(html)

    append_trip(trip, plain_text)

    send_itinerary_email(trip.email, html)

    return {
        "html": html,
        "plain_text": plain_text,
        "email": trip.email
    }
