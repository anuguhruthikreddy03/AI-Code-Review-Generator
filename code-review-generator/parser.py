from pydantic import BaseModel, Field
from typing import List

class CodeReview(BaseModel):
    identified_issues: List[str] = Field(description="List of identified issues, syntax errors, or warnings")
    improvement_suggestions: List[str] = Field(description="List of actionable improvements and suggestions")
    code_quality_level: str = Field(description="Overall code quality level (e.g. High, Medium, Low)")
    review_summary: str = Field(description="A concise summary of the code review findings")