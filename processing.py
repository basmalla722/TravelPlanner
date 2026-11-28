from models import TripRequest


def process_trip_data(form_data):

    destination = form_data.get("Destination", "").strip()

    days = int(form_data.get("Duration (Days)", 1))

    budget = float(form_data.get("Budget (EGP)", 0))

    interests = form_data.get("Interests", "").strip()

    email = form_data.get("User Email", "").strip().lower()

    if not interests:
        interests = "general sightseeing"

    if not destination:
        raise ValueError("Destination is required")

    if days < 1:
        raise ValueError("Invalid duration")

    if budget < 0:
        raise ValueError("Invalid budget")

    if "@" not in email:
        raise ValueError("Invalid email")

    return TripRequest(
        destination=destination,
        days=days,
        budget=budget,
        interests=interests,
        email=email
    )