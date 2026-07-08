from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, vendors, purchase_orders

app = FastAPI(title="Inventory Purchase & Vendor Management")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

app.include_router(vendors.router)

app.include_router(purchase_orders.router)

@app.get("/")
def root():
    return {"message": "API is running"}