from model import llm

def judge_review(code, review):

    prompt = f"""
You are an expert code reviewer.

Code:
{code}

Review:
{review}

Rate review quality from 1 to 10.

Return only the score.
"""

    result = llm.invoke(prompt)

    return result.content