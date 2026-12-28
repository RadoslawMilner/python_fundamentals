# Module 01 — Variables, Data Types & Operators

## EXERCISE 3 – Shopping Cart
item_price = 89.99
quantity = 3
discount = 0.10
shipping_cost = 15.00

items_value = item_price * quantity
print(f"items_value: {items_value}.")
calculated_discount = 1 - discount
print(f"calculated_discount: {calculated_discount}.")
singular_item_price_after_discount = item_price * calculated_discount
print(f"singular_item_price_after_discount: {singular_item_price_after_discount}.")
discounted_items_value = singular_item_price_after_discount * quantity
print(f"discounted_items_value: {discounted_items_value}.")
order_price = discounted_items_value + shipping_cost
print(f"order_price: {order_price}.")
