from fastapi import APIRouter

router = APIRouter()

# Example route to verify router is working
@router.get("/candidates")
def read_candidates():
    return {"message": "Candidates endpoint working."}
