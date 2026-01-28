from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.schemas.job_schema import JobCreateSchema
from app.core.permission import require_roles
from app.models.user import User
from app.models.application import Application

router = APIRouter(prefix="/jobs", tags=["Jobs"])

# ✅ Create Job (Recruiter/Admin only)
@router.post("/")
def create_job(
    job_data: JobCreateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([1, 2]))
):
    new_job = Job(
        title=job_data.title,
        company=job_data.company,
        location=job_data.location,
        salary=job_data.salary,
        description=job_data.description,
        created_by=current_user.id
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {"message": "Job created successfully ✅", "job_id": new_job.id}


# from app.models.application import Application

@router.post("/{job_id}/apply")
def apply_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([3]))
):
    # job exists?
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # prevent duplicate apply
    existing = db.query(Application).filter(
        Application.job_id == job_id,
        Application.candidate_id == current_user.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Already applied for this job")

    new_app = Application(
        job_id=job_id,
        candidate_id=current_user.id
    )
    db.add(new_app)
    db.commit()
    db.refresh(new_app)

    return {"message": "Applied successfully ✅", "application_id": new_app.id}
@router.get("/{job_id}/applications")
def view_job_applications(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([1, 2]))
):
    # job exists check
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # recruiter should view only their jobs (optional best practice)
    if job.created_by != current_user.id and current_user.role_id != 1:
        raise HTTPException(status_code=403, detail="Not allowed to view this job applications")

    apps = db.query(Application).filter(Application.job_id == job_id).all()
    return apps



# ✅ List all jobs (Public)
@router.get("/")
def list_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).all()
    return jobs
