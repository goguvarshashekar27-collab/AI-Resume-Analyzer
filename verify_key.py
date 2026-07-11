import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
print("Key:", key[:10])

client = genai.Client(api_key=key)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Who are you?"
    )

    print("\nSUCCESS")
    print(response.text)

except Exception as e:
    print("\nFAILED")
    print(type(e))
    print(e)

