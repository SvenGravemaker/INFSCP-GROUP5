from typing import Optional

from sqlalchemy import Float
from sqlalchemy.orm import Mapped, mapped_column

from entity.base import Base


class OrderItem(Base):
    __tablename__ = "order_item"

    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int]
    item_id: Mapped[int]
    amount: Mapped[int]
    unit_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
