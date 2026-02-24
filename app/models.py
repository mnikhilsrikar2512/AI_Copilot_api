from pydantic import BaseModel
from typing import Optional

class CopilotRequest(BaseModel):
    text: str
    session_id: Optional[str] = None
    selection: Optional[str] = None
    target_words: Optional[int] = None