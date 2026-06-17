from pydantic import BaseModel
from typing import List


class IngestRequest(BaseModel):
    title: str
    content: str


class QueryRequest(BaseModel):
    question: str


class TestCase(BaseModel):
    question: str
    expected_answer: str


class EvaluateRequest(BaseModel):
    test_cases: List[TestCase]