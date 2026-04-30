from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# ✅ IMPORT ROUTES (ONLY ONCE EACH)
from app.routes.auth_routes import router as auth_router
from app.routes.dashboard_routes import router as dashboard_router
from app.routes.student_routes import router as student_router
from app.routes.faculty_routes import router as faculty_router   # ✅ ONLY THIS
from app.routes.tpo_routes import router as tpo_router

from app.routes.practice import router as practice_router
from app.routes.coding_routes import router as coding_router
from app.routes.programming import router as programming_router
from app.routes.aptitude import router as aptitude_router
from app.routes.score_routes import router as score_router
from app.routes.analytics_routes import router as analytics_router
from app.routes.technical_insights import router as tech_router
from app.routes.coding_dashboard import router as coding_dashboard_router
from app.routes.interview_routes import router as interview_router
from app.routes.password_routes import router as password_router
from app.routes.resume_routes import router as resume_router
from app.routes.chatbot import router as chatbot_router
from app.routes.tpo import router as tpo_notification_router

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ REGISTER ROUTES (ONLY ONCE)
app.include_router(auth_router, prefix="/api")
app.include_router(student_router, prefix="/api/student")
# ✅ CORRECT
app.include_router(faculty_router, prefix="/api/faculty", tags=["Faculty"])
#app.include_router(faculty_router)
app.include_router(tpo_router, prefix="/api/tpo")

app.include_router(dashboard_router, prefix="/api/dashboard")
app.include_router(practice_router, prefix="/api/practice")
app.include_router(coding_router, prefix="/api")
app.include_router(programming_router, prefix="/api/practice")
app.include_router(aptitude_router, prefix="/api/aptitude")
app.include_router(score_router, prefix="/api/score")
app.include_router(analytics_router, prefix="/api/analytics")
app.include_router(tech_router, prefix="/api/analytics")
app.include_router(coding_dashboard_router, prefix="/api/analytics")
app.include_router(interview_router, prefix="/api/interview")
app.include_router(password_router, prefix="/api")
app.include_router(resume_router, prefix="/api/resume")

# Extra
app.include_router(chatbot_router, prefix="/chatbot")
app.include_router(tpo_notification_router, prefix="/tpo")

# Static
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def root():
    return {"message": "Backend running"}