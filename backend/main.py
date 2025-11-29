from fastapi import FastAPI
from tools import availability_tool, booking_tool

app = FastAPI()

app.include_router(availability_tool.router)
app.include_router(booking_tool.router)