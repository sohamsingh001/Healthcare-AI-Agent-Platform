import requests
import json

GEMINI_API_KEY = "AIzaSyADOn-IrvSI-8KbD4b0zsYG6I6ux3DQHIc"

def generate_reminder_message(patient):
    try:
        prompt = f"""
Write a professional and friendly appointment reminder message.

Patient Name: {patient['full_name']}
Doctor Name: {patient['doctor']}
Purpose: {patient['disease']}
Appointment Date: {patient['next_appointment'].strftime('%d %B %Y')}

Rules:
- Be polite and reassuring
- Do not sound robotic
- Keep it large for  300 words and clear
"""

        url = (
            "https://generativelanguage.googleapis.com/v1beta2/"
            "models/text-bison-001:generateText"
            f"?key={GEMINI_API_KEY}"
        )

        payload = {
            "prompt": {
                "text": prompt
            },
            "temperature": 0.4,
            "maxOutputTokens": 120
        }

        headers = {
            "Content-Type": "application/json"
        }

        response = requests.post(
            url,
            headers=headers,
            data=json.dumps(payload),
            timeout=15
        )

        result = response.json()

        return result["candidates"][0]["output"].strip()

    except Exception as e:
        print(" NLP Working ", e)
        return generate_fallback_message(patient)


def generate_fallback_message(patient):
    return f"""
Dear {patient['full_name']},

This is a reminder for your appointment scheduled on
{patient['next_appointment'].strftime('%d %B %Y')} with {patient['doctor']}.

Purpose: {patient['disease']}.

Please arrive on time.
Warm regards,
Clinic Team
""".strip()
