from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Vendor, PurchaseOrder, User
from app.schemas import PurchaseOrderCreate, PurchaseOrderUpdate
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/purchase-orders",
    tags=["Purchase Orders"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def authorize_purchase_access(
    current_user: User = Depends(get_current_user)
):
    if current_user.role not in ["Admin", "Store Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )
    return current_user        

@router.post("/")
def create_purchase_order(
    order: PurchaseOrderCreate,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    vendor = db.query(Vendor).filter(
        Vendor.id == order.vendor_id,
        Vendor.is_deleted == False
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    if not vendor.is_active:
        raise HTTPException(
            status_code=400,
            detail="Vendor is inactive"
        )

    if order.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than 0"
        )

    if order.unit_price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Unit price must be greater than 0"
        )

    total = order.quantity * order.unit_price

    new_order = PurchaseOrder(
        vendor_id=order.vendor_id,
        product_name=order.product_name,
        quantity=order.quantity,
        unit_price=order.unit_price,
        total_amount=total,
        expected_delivery_date=order.expected_delivery_date,
        status=order.status
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "Purchase order created successfully"
    }
    
@router.get("/")
def get_all_purchase_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(authorize_purchase_access)
):
    orders = db.query(PurchaseOrder).all()
    return orders    

@router.get("/{order_id}")
def get_purchase_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(authorize_purchase_access)
):
    order = db.query(PurchaseOrder).filter(
        PurchaseOrder.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Purchase order not found"
        )

    return order

@router.put("/{order_id}")
def update_purchase_order(
    order_id: int,
    order_data: PurchaseOrderUpdate,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    order = db.query(PurchaseOrder).filter(
        PurchaseOrder.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Purchase order not found"
        )

    if order.status == "Received":
        raise HTTPException(
            status_code=400,
            detail="Received orders cannot be edited"
        )

    if order_data.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than 0"
        )

    if order_data.unit_price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Unit price must be greater than 0"
        )

    order.product_name = order_data.product_name
    order.quantity = order_data.quantity
    order.unit_price = order_data.unit_price
    order.total_amount = order_data.quantity * order_data.unit_price
    order.expected_delivery_date = order_data.expected_delivery_date
    order.status = order_data.status

    db.commit()
    db.refresh(order)

    return {
        "message": "Purchase order updated successfully"
    }
    
@router.get("/vendor/{vendor_id}")
def get_purchase_history_by_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    orders = db.query(PurchaseOrder).filter(
        PurchaseOrder.vendor_id == vendor_id
    ).all()

    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No purchase orders found for this vendor"
        )

    return orders    

@router.get("/status/{status}")
def filter_orders_by_status(
    status: str,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    orders = db.query(PurchaseOrder).filter(
        PurchaseOrder.status == status
    ).all()

    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No orders found with this status"
        )

    return orders
    
@router.get("/search/{product_name}")
def search_orders_by_product(
    product_name: str,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    orders = db.query(PurchaseOrder).filter(
        PurchaseOrder.product_name.ilike(f"%{product_name}%")
    ).all()

    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No matching purchase orders found"
        )

    return orders    

@router.get("/page/list")
def get_purchase_orders_paginated(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User =
    Depends(authorize_purchase_access)
):
    if page < 1 or limit < 1:
        raise HTTPException(
            status_code=400,
            detail="Page and limit must be greater than 0"
        )

    orders = (
        db.query(PurchaseOrder)
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return orders