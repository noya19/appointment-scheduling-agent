from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from .availability_tool import atypes
from datetime import datetime
from ulid import ULID

router = APIRouter()

class patient(BaseModel):
    name: str
    phone: int
    email: str

class BookAppointmentType(BaseModel):
    appointment_type: atypes
    date: str
    start_time: str
    patient: patient
    reason: str = Field(max_length=40)


@router.post("/calendly/booking")
def book_appointment(details: BookAppointmentType):
    #1. Validate an verify data
    try:
        valid_date = datetime.strptime(details.date, "%Y-%m-%d").date()
        valid_time = datetime.strptime(details.start_time, "%H:%M")
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail="Invalid date format. Please use YYYY-MM-DD and HH:mm for time"
        )
    
    #2. Generate Unique ID for the booking
    unique_id = str(ULID())
    confirmation_code = 'APT'+str(ULID())

    #3. Register into database
    # since we are mocking we are currently not putting values into any db

    #4. Update details in calendly and return confirmation
    details.date = valid_date,
    details.start_time = valid_time
    return {
        "booking_id": unique_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "details": details
    }

