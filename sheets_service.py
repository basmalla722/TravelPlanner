from datetime import datetime
import json
import os

import gspread

from config import SHEET_ID, GOOGLE_CREDENTIALS
from models import TripRequest

HEADERS = [
    "Timestamp", "Email", "Destination", "Days",
    "Budget (EGP)", "Interests", "Itinerary",
]

# Google Sheets cell limit is 50,000 characters
MAX_CELL_CHARS = 49000

def _format_sheet(sheet) -> None:
    """Keep the sheet clean: clipped text, fixed row height, nice header."""
    sid = sheet.id
    requests = [
        # Clip long text (no wrapping) and align to top
        {"repeatCell": {
            "range": {"sheetId": sid, "startRowIndex": 1},
            "cell": {"userEnteredFormat": {
                "wrapStrategy": "CLIP",
                "verticalAlignment": "TOP",
            }},
            "fields": "userEnteredFormat(wrapStrategy,verticalAlignment)",
        }},
        # Fixed row height for all data rows
        {"updateDimensionProperties": {
            "range": {"sheetId": sid, "dimension": "ROWS", "startIndex": 1},
            "properties": {"pixelSize": 21},
            "fields": "pixelSize",
        }},
        # Bold header with background color
        {"repeatCell": {
            "range": {"sheetId": sid, "startRowIndex": 0, "endRowIndex": 1},
            "cell": {"userEnteredFormat": {
                "backgroundColor": {"red": 0.85, "green": 0.92, "blue": 1.0},
                "textFormat": {"bold": True},
            }},
            "fields": "userEnteredFormat(backgroundColor,textFormat)",
        }},
        # Freeze the header row
        {"updateSheetProperties": {
            "properties": {
                "sheetId": sid,
                "gridProperties": {"frozenRowCount": 1},
            },
            "fields": "gridProperties.frozenRowCount",
        }},
    ]

    # Column widths: A..G
    widths = [150, 200, 150, 60, 110, 220, 500]
    for i, w in enumerate(widths):
        requests.append({"updateDimensionProperties": {
            "range": {
                "sheetId": sid, "dimension": "COLUMNS",
                "startIndex": i, "endIndex": i + 1,
            },
            "properties": {"pixelSize": w},
            "fields": "pixelSize",
        }})

    sheet.spreadsheet.batch_update({"requests": requests})

def append_trip(trip: TripRequest, plain_text: str) -> None:
    """Save the trip request and plain-text itinerary as a new row."""
    cloud_credentials = os.getenv("GOOGLE_CREDENTIALS_JSON", "").strip()
    if not SHEET_ID:
        raise EnvironmentError("SHEET_ID is missing")
    if not cloud_credentials and not GOOGLE_CREDENTIALS:
        raise EnvironmentError("Set GOOGLE_CREDENTIALS_JSON or GOOGLE_CREDENTIALS")

    try:
        if cloud_credentials:
            gc = gspread.service_account_from_dict(json.loads(cloud_credentials))
        else:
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
        _format_sheet(sheet)
    except Exception as exc:
        raise RuntimeError(f"Failed to save to Google Sheets: {exc}") from exc
