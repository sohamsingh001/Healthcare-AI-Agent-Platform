import os
from agent.data_loader import load_patient_data
from agent.date_engine import get_tomorrow_appointments
from agent.nlp_generator import generate_reminder_message
from agent.email_sender import send_email
from agent.whatsapp_sender import send_whatsapp_message
from agent.telegram_sender import send_telegram_message
from agent.report_logger import log_activity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "data", "patients.xlsx")

def main():
    df = load_patient_data(FILE_PATH)
    tomorrow_df = get_tomorrow_appointments(df)

    if tomorrow_df is None or tomorrow_df.empty:
        print("ℹ️ No appointments scheduled for tomorrow.")
        return

    for _, patient in tomorrow_df.iterrows():
        message = generate_reminder_message(patient)

        if not message:
            log_activity(patient["patient_id"], "NLP", "FAILED")
            continue

        # EMAIL
        email_status = send_email(
            patient["email"],
            "Appointment Reminder",
            message
        )
        log_activity(patient["patient_id"], "EMAIL", "SENT" if email_status else "FAILED")

        # WHATSAPP
        wa_status = send_whatsapp_message(
            patient["mobile"],
            message
        )
        log_activity(patient["patient_id"], "WHATSAPP", "SENT" if wa_status else "FAILED")

        # TELEGRAM
        tg_status = send_telegram_message(
            patient["telegram_chat_id"],
            message
        )
        log_activity(patient["patient_id"], "TELEGRAM", "SENT" if tg_status else "FAILED")

        print(f"✅ All reminders processed for {patient['full_name']}")

if __name__ == "__main__":
    main()
