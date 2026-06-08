from dotenv import load_dotenv
from langfuse import Langfuse
from langfuse.callback import CallbackHandler
import os

load_dotenv()

public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
secret_key = os.getenv("LANGFUSE_SECRET_KEY")
host = os.getenv("LANGFUSE_HOST", "https://us.cloud.langfuse.com")

langfuse_client = None
langfuse_handler = None

if public_key and secret_key:
    try:
        langfuse_client = Langfuse(
            public_key=public_key,
            secret_key=secret_key,
            host=host
        )
        langfuse_handler = CallbackHandler(
            public_key=public_key,
            secret_key=secret_key,
            host=host
        )
        print("Langfuse initialized successfully.")
    except Exception as e:
        print(f"Failed to initialize Langfuse: {e}")
else:
    print("Langfuse environment variables are missing or incomplete. Tracing is disabled.")