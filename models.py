from dataclasses import dataclass

@dataclass
class TripRequest:
    destination: str
    days: int
    budget: float
    interests: str
    email: str