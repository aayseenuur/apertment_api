from fastapi import APIRouter

router = APIRouter(
    prefix="/apartments",
    tags=["Apartments"]
)

@router.get("/")
def get_apartments():
    return {"message": "Apartments endpoint çalışıyor"}

@router.post("/")
def create_apartment():
    return {"message": "Yeni apartment oluşturuldu (dummy)"}
