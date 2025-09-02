from agents import Agent,AsyncOpenAI,OpenAIChatCompletionsModel
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("GEMINI_API_KEY")

base_url=os.getenv("BASE_URL")

client = AsyncOpenAI(api_key=key, base_url=base_url)

model = OpenAIChatCompletionsModel(openai_client=client,model="gemini-2.0-flash")
