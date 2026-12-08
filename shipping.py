def shipping_total(subtotal: int, delivery_fee: int) -> int:
    if subtotal >= 500:
        return subtotal
    return subtotal + delivery_fee
