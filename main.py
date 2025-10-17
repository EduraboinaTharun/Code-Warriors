from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import routes
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Medical Prescription Verification")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routes
app.include_router(routes.router)

if __name__ == "__main__":
    uvicorn.run(
        app,
        host=os.getenv("FASTAPI_HOST", "127.0.0.1"),
        port=int(os.getenv("FASTAPI_PORT", 8000))
    )
