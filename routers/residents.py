from fastapi import APIRouter

router = APIRouter(
    prefix="/residents",
    tags=["Residents"]
)

@router.get("/")
def get_residents():
    return {"message": "Residents endpoint çalışıyor"}

@router.post("/")
def create_resident():
    return {"message": "Yeni resident oluşturuldu (dummy)"}
