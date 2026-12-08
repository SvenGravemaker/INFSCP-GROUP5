from datetime import datetime

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from dto.order_item_response import OrderItemRequest
from entity.order import Order
from entity.order_item import OrderItem
from repository.interface.order_repository_interface import OrderRepositoryInterface


class OrderRepository(OrderRepositoryInterface):
    def __init__(self, engine):
        self.engine = engine

    def get_by_id(self, order_id: int) -> Order | None:
        with Session(self.engine) as session:
            return session.get(Order, order_id)

    def get_all(self) -> list[Order]:
        with Session(self.engine) as session:
            return list(session.scalars(select(Order)).all())

    def create(self, order: Order) -> Order:
        with Session(self.engine) as session:
            session.add(order)
            session.commit()
            session.refresh(order)
            return order

    def update(self, order: Order) -> Order | None:
        with Session(self.engine) as session:
            if session.get(Order, order.id) is None:
                return None
            merged = session.merge(order)
            merged.updated_at = datetime.now()
            session.commit()
            session.refresh(merged)
            return merged

    def delete(self, order_id: int) -> bool | None:
        with Session(self.engine) as session:
            order = session.get(Order, order_id)
            if order is None:
                return None
            session.execute(delete(OrderItem).where(OrderItem.order_id == order_id))
            session.delete(order)
            session.commit()
            return True

    def get_items(self, order_id: int) -> list[OrderItem]:
        with Session(self.engine) as session:
            stmt = select(OrderItem).where(OrderItem.order_id == order_id)
            return list(session.scalars(stmt).all())

    def replace_items(self, order_id: int, items: list[OrderItemRequest]) -> list[OrderItem]:
        with Session(self.engine) as session:
            if session.get(Order, order_id) is None:
                return []
            session.execute(delete(OrderItem).where(OrderItem.order_id == order_id))
            replacement = [
                OrderItem(
                    order_id=order_id,
                    item_id=item.item_id,
                    amount=item.amount,
                    unit_price=item.unit_price,
                )
                for item in items
            ]
            session.add_all(replacement)
            session.commit()
            for item in replacement:
                session.refresh(item)
            return replacement
