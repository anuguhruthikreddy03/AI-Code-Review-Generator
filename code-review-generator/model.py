from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()

# Select the first non-empty API key from the environment
api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key or api_key.strip() == "":
    api_key = os.getenv("GEMINI_API_KEY")

# Pass it explicitly if it is not empty to avoid placeholder overriding issues
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    api_key=api_key if (api_key and api_key.strip()) else None
)