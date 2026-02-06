import csv
from datetime import datetime
import os

LOG_FILE = "reports/reminder_log.csv"

def log_activity(patient_id, channel, status):
    os.makedirs("reports", exist_ok=True)
    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "patient_id",
                "channel",
                "status",
                "timestamp"
            ])

        writer.writerow([
            patient_id,
            channel,
            status,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])
