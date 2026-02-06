from config.openai_config import get_openai_client

client = get_openai_client()

def generate_fallback_message(patient):
    return f"""
Dear {patient['full_name']},

This is a gentle reminder about your upcoming appointment scheduled on
{patient['next_appointment'].strftime('%d %B %Y')} with {patient['doctor']}.

Purpose of visit: {patient['disease']}.

Please ensure you arrive on time and carry any previous medical reports if required.
We wish you good health and look forward to assisting you.

Warm regards,
Clinic Support Team
""".strip()


def generate_reminder_message(patient):
    try:
        prompt = f"""
Write a professional and friendly appointment reminder email.

Patient Name: {patient['full_name']}
Doctor Name: {patient['doctor']}
Disease: {patient['disease']}
Appointment Date: {patient['next_appointment'].strftime('%d %B %Y')}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful medical assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("⚠️ NLP API unavailable, switching to fallback NLP")
        return generate_fallback_message(patient)
