import re

from database import SessionLocal
from models import Appointment


sessions = {}


def get_session(user_id="default"):

    if user_id not in sessions:
        sessions[user_id] = {
            "booking": False,
            "step": 0,
            "appointment": {}
        }

    return sessions[user_id]



def reset_session(user_id="default"):

    sessions[user_id] = {
        "booking": False,
        "step": 0,
        "appointment": {}
    }



# ==========================
# Input Validation
# ==========================

def validate_email(email):

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    return re.match(pattern, email)



def validate_phone(phone):

    phone = phone.replace(" ", "")

    return phone.isdigit() and len(phone) >= 10





def handle_conversation(user_id, message):

    session = get_session(user_id)

    message_lower = message.lower()



    # Start appointment booking

    if (
        "appointment" in message_lower
        or "book" in message_lower
        or "booking" in message_lower
    ) and not session["booking"]:

        session["booking"] = True
        session["step"] = 1

        return (
            "Sure, I can help you book an appointment.\n\n"
            "Please provide your full name."
        )



    # Appointment flow

    if session["booking"]:

        step = session["step"]



        # Name

        if step == 1:


            if not message.strip():

                return "Please provide your full name."


            session["appointment"]["name"] = message

            session["step"] = 2


            return "Please provide your phone number."




        # Phone

        elif step == 2:


            if not validate_phone(message):

                return (
                    "Please provide a valid phone number "
                    "with at least 10 digits."
                )


            session["appointment"]["phone"] = message

            session["step"] = 3


            return "Please provide your email address."





        # Email

        elif step == 3:


            if not validate_email(message):

                return "Please provide a valid email address."


            session["appointment"]["email"] = message

            session["step"] = 4


            return "What is your preferred appointment date?"





        # Date

        elif step == 4:


            if not message.strip():

                return "Please provide your preferred appointment date."


            session["appointment"]["date"] = message

            session["step"] = 5


            return "What is your preferred appointment time?"





        # Time + Database Save

        elif step == 5:


            if not message.strip():

                return "Please provide your preferred appointment time."


            session["appointment"]["time"] = message


            data = session["appointment"]



            db = SessionLocal()


            new_appointment = Appointment(
                name=data["name"],
                phone=data["phone"],
                email=data["email"],
                preferred_date=data["date"],
                preferred_time=data["time"]
            )


            db.add(new_appointment)
            db.commit()
            db.close()



            reset_session(user_id)



            return (
                "Your appointment request has been collected successfully.\n\n"
                f"Patient Name: {data['name']}\n"
                f"Phone: {data['phone']}\n"
                f"Email: {data['email']}\n"
                f"Date: {data['date']}\n"
                f"Time: {data['time']}\n\n"
                "This is Demo Data until officially verified."
            )



    return None