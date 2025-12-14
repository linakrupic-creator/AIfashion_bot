# quick_test.py
import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai_client = openai.AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print(f"API Key: {api_key[:10]}...")  

if api_key:
    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello, are you working?"}],
            max_tokens=50
        )
        print("✅ OpenAI API is working!")
        print(response.choices[0].message.content)
    except Exception as e:
        print(f"❌ API Error: {e}")
else:
    print("❌ No API key found in .env file")
