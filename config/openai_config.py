from openai import OpenAI

OPENAI_API_KEY = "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"

def get_openai_client():
    return OpenAI(api_key=OPENAI_API_KEY)
