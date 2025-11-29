from fastapi import APIRouter, HTTPException
from typing import Literal, List, TypedDict
from datetime import datetime
from starlette import status
from json import load

router = APIRouter()

#Constants
appointment_duration = {
    "consultation": 30, 
    "followup": 15,
    "physical": 45,
    "special": 50
}

#Typings for data
atypes = Literal["consultation", "followup", "physical", "special"]


class availableSlotsType(TypedDict):
    start_time: str
    end_time: str
    available: bool

class doctorsScheduleTypes(TypedDict):
    date: str
    day: str
    status: Literal["available", "not-available"]
    available_slots: List[availableSlotsType]


#Utility Function
def loadJSONdata(path: str):
    with open(path, "r") as f:
        data = load(f)
    return data

def checkIfAvailable(schedule: List[availableSlotsType], type: atypes) -> List[availableSlotsType]:
    pass
        

@router.get("/calendly/availability", status_code=status.HTTP_200_OK)
def check_availability(date_arg: str, appointment_type: atypes):

    try:
        # 1. Attempt to parse the string to a date object
        valid_date = datetime.strptime(date_arg, "%Y-%m-%d").date()
        print(valid_date)
    except ValueError:
        # Handles "2025-02-30" or "25-11-2025"
        raise HTTPException(
            status_code=400, 
            detail="Invalid date format. Please use YYYY-MM-DD."
        )

    #2. check if the date requested is > Today
    if valid_date < datetime.now().date():
        raise HTTPException(
            status_code=400,
            detail="Cannot Check Availability for Past Dates"
        )

    #3. Load mock doctor's schedule data and find available timings.
    try:
        schedule_data: List[doctorsScheduleTypes] = loadJSONdata("/home/ayon/Documents/appointment-scheduling-agent/data/doctor_schedule.json")
        day_schedule = {}
        for val in schedule_data:
            if datetime.strptime(val["date"], "%Y-%m-%d").date() == valid_date:
                day_schedule = val
                break
        return day_schedule 

    except LookupError:
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error Occured"
        )

