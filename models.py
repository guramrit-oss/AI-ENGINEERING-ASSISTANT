from pydantic import BaseModel, Field
from typing import List, Optional

class RequirementsAnalysisReport(BaseModel):
    project_scope: str = Field(description="Summary of the requested functionality")
    key_features: List[str] = Field(description="Primary feature list")
    success_criteria: List[str] = Field(description="How success will be measured")
    risks: Optional[List[str]] = Field(default=None, description="Potential implementation risks")

class CodeReviewReport(BaseModel):
    file_reviewed: str = Field(description="Path of file reviewed")
    quality_score: int = Field(description="Quality score out of 10")
    issues_found: List[str] = Field(description="List of issues found")
    recommendations: List[str] = Field(description="List of suggested improvements")

class TestReport(BaseModel):
    total_tests: int = Field(description="Total tests executed")
    passed: int = Field(description="Number of passed tests")
    failed: int = Field(description="Number of failed tests")
    failure_details: Optional[str] = Field(default=None, description="Details of failing tests")

class DocumentationPlan(BaseModel):
    documentation_tasks: List[str] = Field(description="List of documentation deliverables")
    coverage: List[str] = Field(description="Areas to document, such as setup, usage, and architecture")
    next_steps: Optional[List[str]] = Field(default=None, description="Recommended documentation next steps")

class BugInvestigationReport(BaseModel):
    bug_found: bool = Field(description="Whether a bug was identified")
    affected_files: List[str] = Field(description="Files impacted by the bug")
    root_cause: Optional[str] = Field(default=None, description="Root cause summary")
    suggested_fix: Optional[str] = Field(default=None, description="Suggested corrective action")
