from pydantic import BaseModel, Field
from typing import Literal, Optional

class CopilotRequest(BaseModel):
    text: str = Field(max_length=8000)  # leaves room for the reply in the 4k-token model
    mode: Optional[Literal["draft", "explain", "rewrite", "enhance", "shorten", "proofread"]] = None
    tone: Optional[Literal["professional", "friendly", "simple", "persuasive"]] = None
    session_id: Optional[str] = None
    selection: Optional[str] = None
    target_words: Optional[int] = Field(None, ge=1, le=400)  # MAX_TOKENS is about 450 words
