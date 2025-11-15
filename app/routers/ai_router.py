from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.integrations.ai_adapter import AIAdapter

router = APIRouter(prefix="/ai", tags=["ai"])
adapter = AIAdapter()

class TextPayload(BaseModel):
    text: str

@router.post("/process")
async def process_text(payload: TextPayload):
    res = adapter.process(payload.text)
    if not res.get('success'):
        raise HTTPException(status_code=500, detail=res.get('error', 'ai_error'))
    return {'data': res.get('result')}
