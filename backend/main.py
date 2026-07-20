from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from chatbot import ask_gemini
from database import SessionLocal, engine
from models import Base, Appointment


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Rashid Dental AI Assistant",
    version="1.0.0"
)


# ==========================
# CORS
# ==========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================
# Home API
# ==========================

@app.get("/")
def home():
    return {
        "message": "Welcome to Rashid Dental AI Assistant API"
    }


# ==========================
# Health API
# ==========================

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# ==========================
# Student API
# ==========================

@app.get("/student")
def student():
    return {
        "name": "Syeda Tehreem Fatima",
        "degree": "BS Artificial Intelligence"
    }


# ==========================
# Request Models
# ==========================

class ChatRequest(BaseModel):
    message: str


class AppointmentRequest(BaseModel):
    name: str
    phone: str
    email: str
    preferred_date: str
    preferred_time: str



# ==========================
# Chat API
# ==========================

@app.post("/chat")
def chat(request: ChatRequest):

    reply = ask_gemini(request.message)

    return {
        "user_message": request.message,
        "bot_reply": reply
    }



# ==========================
# Manual Appointment API
# ==========================

@app.post("/appointment")
def book_appointment(request: AppointmentRequest):

    db = SessionLocal()

    appointment = Appointment(
        name=request.name,
        phone=request.phone,
        email=request.email,
        preferred_date=request.preferred_date,
        preferred_time=request.preferred_time
    )


    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    appointment_id = appointment.id

    db.close()


    return {
        "message": "Appointment request submitted successfully.",
        "appointment_id": appointment_id
    }



# ==========================
# Get All Appointments
# ==========================

@app.get("/appointments")
def get_appointments():

    db = SessionLocal()

    appointments = db.query(Appointment).all()

    result = []


    for appointment in appointments:

        result.append({
            "id": appointment.id,
            "name": appointment.name,
            "phone": appointment.phone,
            "email": appointment.email,
            "preferred_date": appointment.preferred_date,
            "preferred_time": appointment.preferred_time
        })


    db.close()


    return result