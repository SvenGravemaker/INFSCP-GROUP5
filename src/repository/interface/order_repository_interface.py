from abc import ABC, abstractmethod

from dto.order_item_response import OrderItemRequest
from entity.order import Order
from entity.order_item import OrderItem


class OrderRepositoryInterface(ABC):
    @abstractmethod
    def get_by_id(self, order_id: int) -> Order | None:
        pass

    @abstractmethod
    def get_all(self) -> list[Order]:
        pass

    @abstractmethod
    def create(self, order: Order) -> Order:
        pass

    @abstractmethod
    def update(self, order: Order) -> Order | None:
        pass

    @abstractmethod
    def delete(self, order_id: int) -> bool | None:
        pass

    @abstractmethod
    def get_items(self, order_id: int) -> list[OrderItem]:
        pass

    @abstractmethod
    def replace_items(self, order_id: int, items: list[OrderItemRequest]) -> list[OrderItem]:
        pass
