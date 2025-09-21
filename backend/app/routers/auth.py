from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from ..utils import verify_password, create_access_token, decode_token
from ..database import get_db_connection

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/login")


def authenticate_user(email: str, password: str, conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, password_hash, role FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()

    if not user:
        print(f"User not found for email: {email}")
        return None

    id_, email_, pw_hash, role = user
    print(f"User found: {email_}, verifying password...")

    if verify_password(password, pw_hash):
        print("Password verified successfully")
        return {"id": id_, "email": email_, "role": role}
    else:
        print("Password verification failed")
        return None

router = APIRouter()

@router.post("/login")
async def login():
    return {"message": "login route working"}

@router.post("/api/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    conn = get_db_connection()
    user = authenticate_user(form_data.username, form_data.password, conn)

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(
        data={"sub": user["email"], "id": user["id"], "role": user["role"]}
    )

    return {"access_token": access_token, "token_type": "bearer"}


def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    return payload
