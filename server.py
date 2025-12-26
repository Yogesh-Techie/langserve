from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langserve import add_routes
from langchain_ollama import OllamaLLM

# -------------------------------
# FastAPI App
# -------------------------------
app = FastAPI(
    title="LangServe AI Backend",
    description="Local Ollama-powered AI backend",
    version="1.0.0"
)

# -------------------------------
# CORS Configuration
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to your domain in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Ollama Model (LOCAL)
# -------------------------------
llm = OllamaLLM(
    model="llama3",
    base_url="http://ollama:11434"  # Kubernetes service name
)

# -------------------------------
# LangServe Route
# -------------------------------
add_routes(app, llm, path="/chat")

# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )
