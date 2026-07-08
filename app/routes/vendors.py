from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Vendor, User
from app.schemas import VendorCreate, VendorUpdate
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/vendors",
    tags=["Vendor Management"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can manage vendors"
        )

    existing = db.query(Vendor).filter(
        Vendor.email == vendor.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Vendor email already exists"
        )

    new_vendor = Vendor(
        vendor_name=vendor.vendor_name,
        email=vendor.email,
        phone=vendor.phone,
        address=vendor.address,
        is_active=vendor.is_active
    )

    db.add(new_vendor)
    db.commit()
    db.refresh(new_vendor)

    return {
        "message": "Vendor created successfully"
    }
    
@router.get("/")
def get_all_vendors(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can manage vendors"
        )

    vendors = db.query(Vendor).filter(
        Vendor.is_deleted == False
    ).all()

    return vendors    

@router.get("/{vendor_id}")
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can manage vendors"
        )

    vendor = db.query(Vendor).filter(
        Vendor.id == vendor_id,
        Vendor.is_deleted == False
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return vendor

@router.put("/{vendor_id}")
def update_vendor(
    vendor_id: int,
    vendor_data: VendorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can manage vendors"
        )

    vendor = db.query(Vendor).filter(
        Vendor.id == vendor_id,
        Vendor.is_deleted == False
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    existing = db.query(Vendor).filter(
        Vendor.email == vendor_data.email,
        Vendor.id != vendor_id,
        Vendor.is_deleted == False
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Vendor email already exists"
        )

    vendor.vendor_name = vendor_data.vendor_name
    vendor.email = vendor_data.email
    vendor.phone = vendor_data.phone
    vendor.address = vendor_data.address
    vendor.is_active = vendor_data.is_active

    db.commit()
    db.refresh(vendor)

    return {
        "message": "Vendor updated successfully"
    }
    
@router.delete("/{vendor_id}")
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can manage vendors"
        )

    vendor = db.query(Vendor).filter(
        Vendor.id == vendor_id,
        Vendor.is_deleted == False
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    vendor.is_deleted = True

    db.commit()

    return {
        "message": "Vendor deleted successfully"
    }    
