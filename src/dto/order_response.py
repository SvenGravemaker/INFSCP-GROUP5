from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class OrderResponse(BaseModel):
    id: int = Field(description="Order id")
    client_id: int = Field(description="Client id")
    order_date: datetime = Field(description="Order date")
    request_date: datetime = Field(description="Requested delivery date")
    reference: str = Field(description="Order reference")
    customer_po_number: str = Field(description="Customer purchase order number")
    order_status: str = Field(description="Order status")
    shipping_notes: Optional[str] = Field(description="Shipping notes")
    warehouse_id: int = Field(description="Warehouse id")
    ship_to_client_id: int = Field(description="Ship-to client id")
    bill_to_client_id: int = Field(description="Bill-to client id")
    created_at: datetime = Field(description="Creation date")
    updated_at: Optional[datetime] = Field(description="Last update date")
