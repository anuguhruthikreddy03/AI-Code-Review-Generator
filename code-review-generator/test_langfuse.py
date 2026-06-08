from dotenv import load_dotenv
from langfuse import Langfuse

load_dotenv()

langfuse = Langfuse()

trace = langfuse.trace(
    name="test-trace"
)

trace.update(
    output="Langfuse Working"
)

langfuse.flush()

print("Trace Sent Successfully")