from pydantic import BaseModel, EmailStr
from datetime import date

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
    
class VendorCreate(BaseModel):
    vendor_name: str
    email: EmailStr
    phone: str
    address: str
    is_active: bool = True


class VendorUpdate(BaseModel):
    vendor_name: str
    email: EmailStr
    phone: str
    address: str
    is_active: bool


class VendorResponse(BaseModel):
    id: int
    vendor_name: str
    email: EmailStr
    phone: str
    address: str
    is_active: bool

    class Config:
        from_attributes = True    
        
class PurchaseOrderCreate(BaseModel):
    vendor_id: int
    product_name: str
    quantity: int
    unit_price: float
    expected_delivery_date: date
    status: str = "Pending"


class PurchaseOrderUpdate(BaseModel):
    product_name: str
    quantity: int
    unit_price: float
    expected_delivery_date: date
    status: str


class PurchaseOrderResponse(BaseModel):
    id: int
    vendor_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    expected_delivery_date: date
    status: str

    class Config:
        from_attributes = True        