from typing import Annotated

from fastapi import APIRouter, Body, Path

from dto.error_response import ErrorResponse
from dto.order_item_response import OrderItemRequest, OrderItemResponse
from dto.order_request import OrderRequest
from dto.order_response import OrderResponse
from mapper.order_mapper import OrderMapper
from routes.abstract_route import AbstractRoute
from service.interface.order_service_interface import OrderServiceInterface


class OrderRoutes(AbstractRoute):
    def __init__(self, order_service: OrderServiceInterface):
        self.__order_service = order_service
        self.__router = APIRouter(prefix="/orders", tags=["orders"])

    def map_routes(self) -> APIRouter:
        self.__router.add_api_route("/", self.get_all_orders, methods=["GET"])
        self.__router.add_api_route(
            "/{order_id}",
            self.get_order_by_id,
            methods=["GET"],
            responses={404: {"model": ErrorResponse, "description": "Order not found."}},
        )
        self.__router.add_api_route(
            "/{order_id}/items",
            self.get_items_in_order,
            methods=["GET"],
            responses={404: {"model": ErrorResponse, "description": "Order not found."}},
        )
        self.__router.add_api_route("/", self.create_order, methods=["POST"], status_code=201)
        self.__router.add_api_route(
            "/{order_id}",
            self.update_order,
            methods=["PUT"],
            responses={404: {"model": ErrorResponse, "description": "Order not found."}},
        )
        self.__router.add_api_route(
            "/{order_id}/items",
            self.update_items_in_order,
            methods=["PUT"],
            responses={404: {"model": ErrorResponse, "description": "Order not found."}},
        )
        self.__router.add_api_route(
            "/{order_id}",
            self.delete_order,
            methods=["DELETE"],
            status_code=204,
            responses={404: {"model": ErrorResponse, "description": "Order not found."}},
        )
        return self.__router

    def get_all_orders(self) -> list[OrderResponse]:
        orders = self.__order_service.get_all_orders()
        return [OrderMapper.to_dto(order) for order in orders]

    def get_order_by_id(self, order_id: Annotated[int, Path(description="Id of the order", ge=1)]) -> OrderResponse:
        return OrderMapper.to_dto(self.__order_service.get_order_by_id(order_id))

    def get_items_in_order(self, order_id: Annotated[int, Path(description="Id of the order", ge=1)]) -> list[OrderItemResponse]:
        items = self.__order_service.get_items_in_order(order_id)
        return [OrderMapper.item_to_dto(item) for item in items]

    def create_order(self, order: Annotated[OrderRequest, Body(description="The new order")]) -> OrderResponse:
        return OrderMapper.to_dto(self.__order_service.create_order(order))

    def update_order(
        self,
        order_id: Annotated[int, Path(description="Id of the order", ge=1)],
        order: Annotated[OrderRequest, Body(description="The updated order")],
    ) -> OrderResponse:
        return OrderMapper.to_dto(self.__order_service.update_order(order_id, order))

    def update_items_in_order(
        self,
        order_id: Annotated[int, Path(description="Id of the order", ge=1)],
        items: Annotated[list[OrderItemRequest], Body(description="The order items")],
    ) -> list[OrderItemResponse]:
        updated = self.__order_service.update_items_in_order(order_id, items)
        return [OrderMapper.item_to_dto(item) for item in updated]

    def delete_order(self, order_id: Annotated[int, Path(description="Id of the order", ge=1)]) -> None:
        self.__order_service.delete_order(order_id)
