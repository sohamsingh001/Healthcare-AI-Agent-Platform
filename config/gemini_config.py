import google.generativeai as genai

GEMINI_API_KEY = "AIzaSyCgrDluBTCkZjNh-SnK9CNyTFhNreVkyOY"

def configure_gemini():
    genai.configure(api_key=GEMINI_API_KEY)
