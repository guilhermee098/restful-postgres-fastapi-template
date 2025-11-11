from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config import Settings
from src.routes import user_routes

app = FastAPI(
    title="Simple Postgres App",
    description="A RESTful API for user management with PostgreSQL",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


## TODO: Change allow_origins to the client's URL.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_routes)

@app.get(
    "/",
    tags=["health"], 
    summary="Health check endpoint", 
    description="Check if the API is running"
)
def health_check():
    return {
        "message": "PostgreSQL API is running!",
        "status": "healthy",
        "version": "1.0.0"
    }

