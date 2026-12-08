from dto.order_item_response import OrderItemResponse
from dto.order_response import OrderResponse
from entity.order import Order
from entity.order_item import OrderItem


class OrderMapper:
    @staticmethod
    def to_dto(entity: Order) -> OrderResponse:
        return OrderResponse(
            id=entity.id,
            client_id=entity.client_id,
            order_date=entity.order_date,
            request_date=entity.request_date,
            reference=entity.reference,
            customer_po_number=entity.customer_po_number,
            order_status=entity.order_status,
            shipping_notes=entity.shipping_notes,
            warehouse_id=entity.warehouse_id,
            ship_to_client_id=entity.ship_to_client_id,
            bill_to_client_id=entity.bill_to_client_id,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )

    @staticmethod
    def item_to_dto(entity: OrderItem) -> OrderItemResponse:
        return OrderItemResponse(
            id=entity.id,
            order_id=entity.order_id,
            item_id=entity.item_id,
            amount=entity.amount,
            unit_price=entity.unit_price,
        )
