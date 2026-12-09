from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from typing import Optional
from processing import process_trip_data
from chain import generate_itinerary

app = FastAPI(title="TravelPlanner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TripRequestPayload(BaseModel):
    destination: str = Field(..., min_length=1)
    days: int = Field(..., gt=0)
    budget: float = Field(..., ge=0)
    interests: Optional[str] = Field(None)
    email: str = Field(..., pattern=r"^[^@]+@[^@]+\.[^@]+$")

    @validator("destination")
    def validate_destination(cls, v):
        if not v or not v.strip():
            raise ValueError("Destination cannot be empty")
        return v.strip()

    @validator("interests", pre=True, always=True)
    def validate_interests(cls, v):
        if v is None or not v.strip():
            return "general sightseeing"
        return v.strip()

    @validator("email")
    def validate_email(cls, v):
        return v.strip().lower()

class TripResponsePayload(BaseModel):
    html: str
    email: str

class HealthResponse(BaseModel):
    status: str

class ErrorResponse(BaseModel):
    detail: str

@app.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK
)
async def health_check():
    return {"status": "ok"}

@app.post(
    "/api/plan-trip",
    response_model=TripResponsePayload,
    status_code=status.HTTP_200_OK,
    responses={
        400: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    }
)
async def plan_trip(payload: TripRequestPayload):
    try:
        form_data = {
            "Destination": payload.destination,
            "Duration (Days)": payload.days,
            "Budget (EGP)": payload.budget,
            "Interests": payload.interests,
            "User Email": payload.email,
        }
        
        trip = process_trip_data(form_data)
        
        html = generate_itinerary(trip)
        
        if not html or not html.strip():
            raise ValueError("AI itinerary generation failed")
        
        return TripResponsePayload(
            html=html,
            email=trip.email
        )
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
