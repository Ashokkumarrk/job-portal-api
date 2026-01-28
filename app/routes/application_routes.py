from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.application import Application
from app.models.job import Job
from app.models.user import User
from app.core.permission import require_roles
from app.schemas.application_schema import ApplicationStatusUpdateSchema

router = APIRouter(prefix="/applications", tags=["Applications"])


# ✅ Candidate: view my applications
@router.get("/my")
def my_applications(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([3]))
):
    apps = db.query(Application).filter(Application.candidate_id == current_user.id).all()
    return apps


# ✅ Recruiter/Admin: update application status
@router.patch("/{app_id}")
def update_application_status(
    app_id: int,
    data: ApplicationStatusUpdateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([1, 2]))
):
    app_obj = db.query(Application).filter(Application.id == app_id).first()
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    app_obj.status = data.status
    db.commit()
    db.refresh(app_obj)

    return {"message": "Status updated ✅", "application": app_obj}
