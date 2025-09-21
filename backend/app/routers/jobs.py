from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db_connection
from app.routers.auth import get_current_user

router = APIRouter()

# Get all jobs
@router.get("/jobs")
def get_jobs(current_user=Depends(get_current_user)):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()
    cursor.close()
    conn.close()
    return jobs

# Create a new job
@router.post("/jobs")
def create_job(job: dict, current_user=Depends(get_current_user)):
    if current_user['role'] not in ['admin', 'recruiter']:
        raise HTTPException(status_code=403, detail="Not authorized to create job")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO jobs (title, description, required_skills, recruiter_id) VALUES (%s, %s, %s, %s)",
        (job.get('title'), job.get('description'), job.get('required_skills'), current_user.get('id'))
    )
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Job created successfully"}
