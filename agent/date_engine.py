from datetime import datetime, timedelta

def get_tomorrow_appointments(df):
    if df is None:
        return None

    today = datetime.now().date()
    tomorrow = today + timedelta(days=1)

    df["appointment_date"] = df["next_appointment"].dt.date

    tomorrow_df = df[df["appointment_date"] == tomorrow]

    return tomorrow_df
