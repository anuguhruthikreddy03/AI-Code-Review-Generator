import json
import re
from dotenv import load_dotenv
from model import llm
from parser import CodeReview
from prompt import prompt
from langchain_core.output_parsers import PydanticOutputParser
from langfuse import Langfuse
from judge import judge_review

load_dotenv()

# Instantiate Langfuse
langfuse = Langfuse()

# Set up Pydantic parser
parser = PydanticOutputParser(pydantic_object=CodeReview)

# Test cases specified in problem statement & test cases
test_cases = [
    {
        "name": "correct_code",
        "language": "python",
        "code": """def add_numbers(a: int, b: int) -> int:
    \"\"\"Adds two integers and returns the sum.\"\"\"
    return a + b
"""
    },
    {
        "name": "syntax_issue",
        "language": "python",
        "code": """for i in range(5)
    print(i)
"""
    },
    {
        "name": "poor_naming_or_readability",
        "language": "python",
        "code": """def f(x):
    y = 3.14159
    res = y * (x ** 2)
    return res
"""
    }
]

print("Starting evaluation runs...")

def extract_json_content(content: str) -> str:
    content = content.strip()
    if content.startswith("```json"):
        content = content[7:]
    if content.startswith("```"):
        content = content[3:]
    if content.endswith("```"):
        content = content[:-3]
    return content.strip()

def parse_score(score_str: str) -> float:
    match = re.search(r"(\d+(\.\d+)?)", score_str)
    if match:
        return float(match.group(1))
    return 5.0  # fallback

for tc in test_cases:
    print(f"\nRunning test case: '{tc['name']}'")
    
    # Create trace
    trace = langfuse.trace(
        name="code-review-eval",
        user_id="evaluation-runner",
        metadata={
            "language": tc["language"],
            "test_case_name": tc["name"]
        }
    )
    
    try:
        # Format chat template
        formatted_messages = prompt.format_messages(
            code=tc["code"],
            language=tc["language"],
            format_instructions=parser.get_format_instructions()
        )
        
        # Invoke LLM with callbacks
        response = llm.invoke(
            formatted_messages,
            config={
                "callbacks": [trace.get_langchain_handler()]
            }
        )
        
        raw_output = response.content
        cleaned_output = extract_json_content(raw_output)
        
        # Verify it parses correctly
        result = parser.parse(cleaned_output)
        result_dict = result.model_dump()
        
        # Call judge model
        judge_output = judge_review(tc["code"], json.dumps(result_dict))
        score_val = parse_score(judge_output)
        
        # Score the trace in Langfuse
        trace.score(
            name="judge_evaluation_score",
            value=score_val,
            comment=f"Judge feedback: {judge_output.strip()}"
        )
        
        print(f"-> Generated Review:\n{json.dumps(result_dict, indent=2)}")
        print(f"-> Judge Quality Score: {score_val}/10")
        
    except Exception as e:
        print(f"-> Error occurred: {str(e)}")
        trace.score(
            name="judge_evaluation_score",
            value=0.0,
            comment=f"Execution error: {str(e)}"
        )

# Flush traces to Langfuse
langfuse.flush()
print("\nEvaluation Completed and sent to Langfuse!")