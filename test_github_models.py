import asyncio
import os
from openai import AsyncOpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

async def test_connection():
    api_key = os.getenv("GITHUB_TOKEN")
    if not api_key:
        print("❌ ERROR: GITHUB_TOKEN not found in .env file")
        return False
    
    client = AsyncOpenAI(
        base_url="https://models.github.ai/inference",
        api_key=api_key
    )
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Say 'Hello, AI Agent!'"}]
        )
        print("✅ SUCCESS! GitHub Models working!")
        print(f"Response: {response.choices[0].message.content}")
        return True
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

# Run the test
asyncio.run(test_connection())
