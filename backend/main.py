"""Sahayak AI — FastAPI Backend
Proactive Government Scheme Access Platform"""

import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routers import schemes, beneficiaries, eligibility, documents, alerts, csc

app = FastAPI(
    title="Sahayak AI",
    description="Proactive Government Scheme Access Platform",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routers
app.include_router(schemes.router, prefix="/api/v1/schemes", tags=["Schemes"])
app.include_router(beneficiaries.router, prefix="/api/v1/beneficiaries", tags=["Beneficiaries"])
app.include_router(eligibility.router, prefix="/api/v1/eligibility", tags=["Eligibility"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["Alerts"])
app.include_router(csc.router, prefix="/api/v1/csc", tags=["CSC Operator"])

# Serve frontend
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', 'frontend')

if os.path.exists(FRONTEND_DIR):
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_DIR, "assets")), name="assets")
    app.mount("/css", StaticFiles(directory=os.path.join(FRONTEND_DIR, "css")), name="css")
    app.mount("/js", StaticFiles(directory=os.path.join(FRONTEND_DIR, "js")), name="js")

@app.get("/")
async def serve_index():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Sahayak AI API is running", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Sahayak AI"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
