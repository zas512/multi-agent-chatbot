from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.middlewares.exception_handlers import catch_exception_middlware

app = FastAPI(
    title="Multi Agent Chatbot", description="Backend for multi-agent chatbot"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Middlewares
app.middleware("http")(catch_exception_middlware)

# Routers


@app.get("/")
async def read_root():
    return {"Hello": "World"}
