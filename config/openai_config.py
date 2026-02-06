from openai import OpenAI

OPENAI_API_KEY = "" # 🔑 Put your OpenAI API key here

def get_openai_client():
    return OpenAI(api_key=OPENAI_API_KEY)
