from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class OrderRequest(BaseModel):
    client_id: int = Field(description="Client id", ge=1)
    order_date: datetime = Field(description="Order date")
    request_date: datetime = Field(description="Requested delivery date")
    reference: str = Field(description="Order reference", min_length=1)
    customer_po_number: str = Field(description="Customer purchase order number", min_length=1)
    order_status: str = Field(description="Order status", min_length=1)
    shipping_notes: Optional[str] = Field(default=None, description="Shipping notes")
    warehouse_id: int = Field(description="Warehouse id", ge=1)
    ship_to_client_id: int = Field(description="Ship-to client id", ge=1)
    bill_to_client_id: int = Field(description="Bill-to client id", ge=1)
