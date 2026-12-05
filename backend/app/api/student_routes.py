import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import User, StudentProfile
from backend.app.schemas.all_schemas import StudentProfileUpdate, StudentProfileOut
from backend.app.api.auth_routes import get_current_user

router = APIRouter(prefix="/student", tags=["Student Profile"])

@router.get("/profile", response_model=StudentProfileOut)
def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
    return profile

@router.put("/profile", response_model=StudentProfileOut)
def update_profile(
    profile_in: StudentProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)
    
    update_data = profile_in.model_dump(exclude_unset=True)
    if update_data.get("consent_given") and not profile.consent_given:
        profile.consent_date = datetime.datetime.utcnow()
        
    for key, value in update_data.items():
        setattr(profile, key, value)
        
    db.commit()
    db.refresh(profile)
    return profile

@router.post("/consent")
def give_consent(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)
    profile.consent_given = True
    profile.consent_date = datetime.datetime.utcnow()
    db.commit()
    return {"message": "Informed consent recorded successfully", "consent_date": profile.consent_date}
