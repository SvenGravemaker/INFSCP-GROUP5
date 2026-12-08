from datetime import datetime

from dto.order_item_response import OrderItemRequest
from dto.order_request import OrderRequest
from entity.order import Order
from entity.order_item import OrderItem
from exceptions.order_not_found_error import OrderNotFoundError
from repository.interface.order_repository_interface import OrderRepositoryInterface
from service.interface.order_service_interface import OrderServiceInterface


class OrderService(OrderServiceInterface):
    def __init__(self, order_repository: OrderRepositoryInterface):
        self._order_repository = order_repository

    def get_all_orders(self) -> list[Order]:
        return self._order_repository.get_all()

    def get_order_by_id(self, order_id: int) -> Order:
        order = self._order_repository.get_by_id(order_id)
        if order is None:
            raise OrderNotFoundError(order_id)
        return order

    def create_order(self, order_request: OrderRequest) -> Order:
        now = datetime.now()
        order = Order(
            client_id=order_request.client_id,
            order_date=order_request.order_date,
            request_date=order_request.request_date,
            reference=order_request.reference,
            customer_po_number=order_request.customer_po_number,
            order_status=order_request.order_status,
            shipping_notes=order_request.shipping_notes,
            warehouse_id=order_request.warehouse_id,
            ship_to_client_id=order_request.ship_to_client_id,
            bill_to_client_id=order_request.bill_to_client_id,
            created_at=now,
        )
        return self._order_repository.create(order)

    def update_order(self, order_id: int, order_request: OrderRequest) -> Order:
        existing = self._order_repository.get_by_id(order_id)
        if existing is None:
            raise OrderNotFoundError(order_id)

        for key, value in order_request.model_dump().items():
            setattr(existing, key, value)

        updated = self._order_repository.update(existing)
        if updated is None:
            raise OrderNotFoundError(order_id)
        return updated

    def delete_order(self, order_id: int) -> bool:
        if self._order_repository.delete(order_id) is not True:
            raise OrderNotFoundError(order_id)
        return True

    def get_items_in_order(self, order_id: int) -> list[OrderItem]:
        self.get_order_by_id(order_id)
        return self._order_repository.get_items(order_id)

    def update_items_in_order(self, order_id: int, items: list[OrderItemRequest]) -> list[OrderItem]:
        self.get_order_by_id(order_id)
        return self._order_repository.replace_items(order_id, items)
