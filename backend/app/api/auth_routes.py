import datetime
import random
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import User, StudentProfile
from backend.app.schemas.all_schemas import UserRegister, UserLogin, PasswordReset, Token, UserOut
from backend.app.services.auth_service import (
    verify_password, get_password_hash, create_access_token, decode_token
)

router = APIRouter(prefix="/auth", tags=["Authentication"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login", auto_error=False)

def ensure_default_users_seeded(db: Session):
    # Ensure default student demo user exists
    student = db.query(User).filter(User.email == "student@university.edu").first()
    if not student:
        student = User(
            name="Alex Morgan",
            email="student@university.edu",
            password_hash=get_password_hash("Password123!"),
            role="student",
            participant_id="PSA-2026-1001"
        )
        db.add(student)
        db.commit()
        db.refresh(student)
        prof = StudentProfile(
            user_id=student.id,
            age_group="18-22",
            gender="Prefer not to say",
            course="Computer Science & Engineering",
            year_of_study="Year 3",
            institution="University College of Engineering"
        )
        db.add(prof)
        db.commit()

def get_current_user(
    request: Request = None,
    token_header: Optional[str] = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials or token expired",
        headers={"WWW-Authenticate": "Bearer"},
    )
    token = token_header
    if not token and request:
        cookie_token = request.cookies.get("access_token")
        if cookie_token:
            token = cookie_token.replace("Bearer ", "").strip()

    if not token:
        raise credentials_exception

    payload = decode_token(token)
    if payload is None:
        raise credentials_exception
    user_id = payload.get("sub")
    if user_id is None:
        raise credentials_exception
    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user

@router.post("/register", response_model=Token)
def register(user_in: UserRegister, response: Response, db: Session = Depends(get_db)):
    clean_email = user_in.email.strip().lower()
    existing = db.query(User).filter(User.email == clean_email).first()
    if existing:
        raise HTTPException(status_code=400, detail="An account with this email already exists")
    
    if user_in.role and user_in.role != "student":
        raise HTTPException(status_code=400, detail="Only student accounts are supported.")

    # Generate Unique Student Research Participant ID
    prefix = "PSA-2026-"
    while True:
        rand_suffix = random.randint(1000, 9999)
        participant_id = f"{prefix}{rand_suffix}"
        if not db.query(User).filter(User.participant_id == participant_id).first():
            break
    
    user = User(
        name=user_in.name.strip(),
        email=clean_email,
        password_hash=get_password_hash(user_in.password),
        role="student",
        participant_id=participant_id
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Create Student Profile
    profile = StudentProfile(
        user_id=user.id,
        age_group=user_in.age_group or "18-22",
        gender=user_in.gender or "Prefer not to say",
        course=user_in.course or "Computer Science & Engineering",
        year_of_study=user_in.year_of_study or "Year 3",
        institution=user_in.institution or "University College of Engineering"
    )
    db.add(profile)
    db.commit()
    
    access_token = create_access_token(data={"sub": str(user.id), "role": user.role})
    
    # Set 2-Hour Session & Auth Cookies
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        max_age=7200,
        samesite="lax",
        path="/"
    )
    response.set_cookie(
        key="speakease_session",
        value=f"sess_{user.id}_{int(datetime.datetime.utcnow().timestamp())}",
        max_age=7200,
        samesite="lax",
        path="/"
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "participant_id": user.participant_id
    }

@router.post("/login", response_model=Token)
def login(login_in: UserLogin, response: Response, db: Session = Depends(get_db)):
    clean_email = login_in.email.strip().lower()
    user = db.query(User).filter(User.email == clean_email).first()
    if not user or not verify_password(login_in.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid email or password")
    
    if user.role != "student":
        raise HTTPException(status_code=403, detail="Access denied. Only student accounts are supported.")
        
    access_token = create_access_token(data={"sub": str(user.id), "role": user.role})
    
    # Set 2-Hour Session & Auth Cookies
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        max_age=7200,
        samesite="lax",
        path="/"
    )
    response.set_cookie(
        key="speakease_session",
        value=f"sess_{user.id}_{int(datetime.datetime.utcnow().timestamp())}",
        max_age=7200,
        samesite="lax",
        path="/"
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "participant_id": user.participant_id
    }

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie(key="access_token", path="/")
    response.delete_cookie(key="speakease_session", path="/")
    return {"message": "Logged out successfully, session cookies cleared."}

@router.get("/session")
def get_session_info(request: Request, current_user: User = Depends(get_current_user)):
    return {
        "session_active": True,
        "user_id": current_user.id,
        "name": current_user.name,
        "role": current_user.role,
        "participant_id": current_user.participant_id,
        "cookies_detected": list(request.cookies.keys()),
        "session_id": request.cookies.get("speakease_session", f"sess_{current_user.id}"),
        "token_type": "Bearer JWT (HS256)",
        "expires_in_hours": 2
    }

@router.post("/reset-password")
def reset_password(reset_in: PasswordReset, db: Session = Depends(get_db)):
    clean_email = reset_in.email.strip().lower()
    user = db.query(User).filter(User.email == clean_email).first()
    if not user:
        raise HTTPException(status_code=404, detail="No account registered with this email address")
    
    user.password_hash = get_password_hash(reset_in.new_password)
    db.commit()
    return {"message": "Password updated successfully. You can now log in with your new password."}

@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
