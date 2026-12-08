from exceptions.not_found_error import NotFoundError


class OrderNotFoundError(NotFoundError):
    def __init__(self, order_id: int):
        super().__init__("Order", order_id)
