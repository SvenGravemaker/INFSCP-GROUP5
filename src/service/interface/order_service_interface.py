from abc import ABC, abstractmethod

from dto.order_item_response import OrderItemRequest
from dto.order_request import OrderRequest
from entity.order import Order
from entity.order_item import OrderItem


class OrderServiceInterface(ABC):
    @abstractmethod
    def get_all_orders(self) -> list[Order]:
        pass

    @abstractmethod
    def get_order_by_id(self, order_id: int) -> Order:
        pass

    @abstractmethod
    def create_order(self, order_request: OrderRequest) -> Order:
        pass

    @abstractmethod
    def update_order(self, order_id: int, order_request: OrderRequest) -> Order:
        pass

    @abstractmethod
    def delete_order(self, order_id: int) -> bool:
        pass

    @abstractmethod
    def get_items_in_order(self, order_id: int) -> list[OrderItem]:
        pass

    @abstractmethod
    def update_items_in_order(self, order_id: int, items: list[OrderItemRequest]) -> list[OrderItem]:
        pass
