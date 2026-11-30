from datetime import datetime

import gspread

from config import SHEET_ID, GOOGLE_CREDENTIALS
from models import TripRequest

HEADERS = [
    "Timestamp", "Email", "Destination", "Days",
    "Budget (EGP)", "Interests", "Itinerary",
]

# Google Sheets cell limit is 50,000 characters
MAX_CELL_CHARS = 49000


def append_trip(trip: TripRequest, plain_text: str) -> None:
    """Save the trip request and plain-text itinerary as a new row."""
    if not SHEET_ID or not GOOGLE_CREDENTIALS:
        raise EnvironmentError(
            "SHEET_ID or GOOGLE_CREDENTIALS is not set in .env"
        )

    try:
        gc = gspread.service_account(filename=GOOGLE_CREDENTIALS)
        sheet = gc.open_by_key(SHEET_ID).sheet1

        # Add header row if the sheet is empty
        if not sheet.row_values(1):
            sheet.append_row(HEADERS)

        sheet.append_row([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            trip.email,
            trip.destination,
            trip.days,
            trip.budget,
            trip.interests,
            plain_text[:MAX_CELL_CHARS],
        ])
    except Exception as exc:
        raise RuntimeError(f"Failed to save to Google Sheets: {exc}") from exc