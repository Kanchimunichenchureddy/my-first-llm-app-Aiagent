from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
import json
import logging

# Import our custom AI logic from the other file
from gemini_engine import get_gemini_stream

# Set up logging so we can see errors in the terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/chat")
async def chat(request: Request):
    try:
        data = await request.json()
        user_message = data.get("message")
        logger.info(f"User Message: {user_message}")

        async def generate_chunks():
            try:
                stream = get_gemini_stream(user_message)
                
                for chunk in stream:
                    # Check if there is text to send
                    if hasattr(chunk, 'text') and chunk.text:
                        logger.info(f"Sending chunk: {chunk.text[:20]}...")
                        yield f"data: {json.dumps({'text': chunk.text})}\n\n"
                    else:
                        # If Gemini blocks a message for safety, we should explain why
                        logger.warning("Gemini sent an empty chunk (possibly safety filter).")
            
            except Exception as stream_err:
                logger.error(f"Streaming Error: {stream_err}")
                yield f"data: {json.dumps({'text': ' [Error: AI Connection Interrupted] '})}\n\n"

        return StreamingResponse(generate_chunks(), media_type="text/event-stream")

    except Exception as e:
        logger.error(f"Chat Route Error: {e}")
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
