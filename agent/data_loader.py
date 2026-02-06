import pandas as pd

REQUIRED_COLUMNS = [
    "patient_id",
    "full_name",
    "email",
    "mobile",
    "next_appointment",
    "disease",
    "doctor"
]

def load_patient_data(file_path):
    try:
        df = pd.read_excel(file_path, engine="openpyxl")

        # Check required columns
        missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing columns: {missing_cols}")

        # Convert date column to datetime
        df["next_appointment"] = pd.to_datetime(df["next_appointment"])

        return df

    except Exception as e:
        print("❌ Error loading patient data:", e)
        return None
