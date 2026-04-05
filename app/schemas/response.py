from pydantic import BaseModel
from typing import List

class ValidationResponse(BaseModel):
    status: str
    issues: List[str]