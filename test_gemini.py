# test_gemini.py
from google import genai

client = genai.Client(api_key="AIzaSyCgrDluBTCkZjNh-SnK9CNyTFhNreVkyOY")

response = client.models.generate_content(
    model="gemini-pro",
    contents="Say hello in one sentence"
)

print(response.text)
