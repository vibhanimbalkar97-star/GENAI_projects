from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.research import router

app = FastAPI(title="Multi-Agent AI Research System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost","http://localhost:5173", "https://multi-agent-ai-research-frontend.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/research")

@app.get("/")
def home():
    return {"message": "AI Research API is running"}