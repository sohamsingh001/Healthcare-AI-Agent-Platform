from agent.nlp_generator import generate_reminder_message
from datetime import datetime

dummy_patient = {
    "full_name": "Soham Singh",
    "doctor": "Dr. Mehta",
    "disease": "Dental Checkup",
    "next_appointment": datetime.now()
}

print(generate_reminder_message(dummy_patient))
