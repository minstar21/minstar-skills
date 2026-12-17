def total_shipping(orders):
    return sum(order["shipping_fee"] for order in orders)
