from fastapi import FastAPI
from database import Base, engine
from routers import auth, users, apartments, residents, payments

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Apartment Management API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(apartments.router)
app.include_router(residents.router)
app.include_router(payments.router)

@app.get("/")
def root():
    return {"message": "API çalışıyor 🚀"}
