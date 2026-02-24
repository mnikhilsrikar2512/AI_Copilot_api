from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from .models import CopilotRequest
from .generator import generate_content

app = FastAPI(title="Universal AI Copilot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/copilot/improve")
async def improve(request: CopilotRequest):
    try:
        improved = generate_content(request.text, request.target_words)
        return {
            "original": request.text,
            "improved": improved
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/copilot/edit")
async def edit(request: CopilotRequest):
    try:
        output = generate_content(request.text, request.target_words)
        return {"result": output}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))