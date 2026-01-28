from fastapi import FastAPI
from app.models.job import Job
from app.database import Base, engine
from app.models.user import User, Role
from app.routes.auth_routes import router as auth_router
from app.routes.user_routes import router as user_router
from app.routes.job_routes import router as job_router
from app.models.application import Application
from app.routes.application_routes import router as application_router


app = FastAPI(title="Job Portal Backend API")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(job_router)
app.include_router(application_router)


@app.get("/")
def home():
    return {"message": "Job Portal API running successfully ✅"}
