from fastapi import APIRouter

router = APIRouter()

# Example endpoint to verify router works
@router.get("/applications")
def read_applications():
    return {"message": "Applications endpoint working."}
