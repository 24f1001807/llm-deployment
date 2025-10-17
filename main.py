from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv

load_dotenv()  # Load .env file

app = FastAPI()

EXPECTED_SECRET = os.getenv("API_SECRET")  # No hardcoded default

@app.post("/api")
async def receive_request(request: Request):
    try:
        data = await request.json()
    except Exception:
        return JSONResponse({"error": "Invalid JSON"}, status_code=400)

    secret = data.get("secret")
    if secret != EXPECTED_SECRET:
        return JSONResponse({"error": "Unauthorized - invalid secret"}, status_code=403)

    email = data.get("email", "unknown")
    task = data.get("task", "unknown")
    round_ = data.get("round", "unknown")

    print(f"✅ Received request for {email=} {task=} {round_=}")

    return JSONResponse({
        "status": "ok",
        "task": task,
        "round": round_,
        "message": "Request received and verified successfully."
    })

@app.get("/")
def root():
    return {"message": "API is running. Use POST /api."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
