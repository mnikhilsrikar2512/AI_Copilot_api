import logging

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .auth import customer
from .models import CopilotRequest
from .generator import generate_content

app = FastAPI(title="Universal AI Copilot", dependencies=[Depends(customer)])


def run(request: CopilotRequest):
    try:
        return generate_content(request.text, request.target_words, request.mode, request.tone)
    except Exception:
        # The details go to the server log, not to the customer
        logging.exception("Generation failed")
        raise HTTPException(status_code=500, detail="The text could not be generated. Please try again.")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Plain "def" runs in a worker thread, so a slow generation does not freeze the server
@app.post("/copilot/improve")
def improve(request: CopilotRequest):
    return {
        "original": request.text,
        "improved": run(request)
    }

@app.post("/copilot/edit")
def edit(request: CopilotRequest):
    return {"result": run(request)}
