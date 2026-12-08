from typing import Optional

from pydantic import BaseModel, Field


class OrderItemRequest(BaseModel):
    item_id: int = Field(description="Item id", ge=1)
    amount: int = Field(description="Ordered amount", ge=0)
    unit_price: Optional[float] = Field(default=None, description="Unit price")


class OrderItemResponse(BaseModel):
    id: int = Field(description="Order item id")
    order_id: int = Field(description="Order id")
    item_id: int = Field(description="Item id")
    amount: int = Field(description="Ordered amount")
    unit_price: Optional[float] = Field(default=None, description="Unit price")
