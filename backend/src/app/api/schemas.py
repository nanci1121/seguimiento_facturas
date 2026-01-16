from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from ..database.models import InvoiceStatus

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

class InvoiceBase(BaseModel):
    invoice_number: Optional[str] = None
    issuer_name: Optional[str] = None
    issuer_tax_id: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_tax_id: Optional[str] = None
    date_issued: Optional[datetime] = None
    subtotal: float = 0.0
    tax_amount: float = 0.0
    total_amount: float = 0.0
    currency: str = "MXN"
    status: InvoiceStatus = InvoiceStatus.PENDING

class InvoiceCreate(InvoiceBase):
    pass

class InvoiceResponse(InvoiceBase):
    id: int
    uuid: Optional[str] = None
    date_created: datetime
    
    class Config:
        from_attributes = True

class DashboardMetrics(BaseModel):
    total_invoiced: float
    pending_count: int
    processed_count: int
    top_clients: List[dict]
    monthly_evolution: List[dict]
    providers_breakdown: dict = {}
