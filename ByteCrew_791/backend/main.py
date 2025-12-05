#main.py
import os
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from google.adk.cli.fast_api import get_fast_api_app
from services.service import GradeService
from routers import grades, teachers
from repos.repo import GradeRepo
from constants import DB_NAME

print("DEBUG: main.py - Script started.")

from agent.agent import root_agent 
print("DEBUG: main.py - Agent imported.")

repo = GradeRepo(DB_NAME)
service = GradeService(repo)

# Get the directory where main.py is located
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Configure allowed origins for CORS
ALLOWED_ORIGINS = [
    "*"  # Only use this for development
]

SERVE_WEB_INTERFACE = True

# Call the function to get the FastAPI app instance
app = get_fast_api_app(
    agents_dir=AGENT_DIR, 
    allow_origins=ALLOWED_ORIGINS, 
    web=SERVE_WEB_INTERFACE,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# This is your existing router for grades
app.include_router(grades.router, prefix="/grades", tags=["Grades"])
app.include_router(teachers.router, prefix="/teachers", tags=["Teachers"])

if __name__ == "__main__":
    print("INFO: Starting Uvicorn Agent Server...")
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8081 
    )