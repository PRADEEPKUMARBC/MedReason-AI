"""
FastAPI application for clinical decision support
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api import routes

# Create app
app = FastAPI(
    title="Medical Decision Support API",
    description="Clinical decision support system using AI",
    version="1.0.0"
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(routes.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Medical Decision Support API",
        "docs": "/docs",
        "health": "/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)