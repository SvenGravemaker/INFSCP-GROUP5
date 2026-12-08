from datetime import datetime
from typing import Optional

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class Order(Base):
    __tablename__ = "order"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int]
    order_date: Mapped[datetime] = mapped_column(DateTime)
    request_date: Mapped[datetime] = mapped_column(DateTime)
    reference: Mapped[str] = mapped_column(String(100))
    customer_po_number: Mapped[str] = mapped_column(String(100))
    order_status: Mapped[str] = mapped_column(String(50))
    shipping_notes: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    warehouse_id: Mapped[int]
    ship_to_client_id: Mapped[int]
    bill_to_client_id: Mapped[int]
    created_at: Mapped[datetime] = mapped_column(DateTime)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
