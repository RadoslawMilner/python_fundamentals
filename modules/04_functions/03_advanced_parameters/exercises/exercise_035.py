# Module 04.3 - Functions: Advanced Parameters

## EXERCISE 35 - Combing Parameters
def create_product(name, price, quantity=1, **kwargs):
    return dict(
        name = name,
        price = price,
        quantity = quantity,
        order_value = price * quantity,
        extra_info = kwargs
    )

create_product("Laptop", 4500, 2, category="Electronics", brand="Lenovo")
# {'name': 'Laptop', 'price': 4500, 'quantity': 2, 'order_value': 9000, 'extra_info': {'category': 'Electronics', 'brand': 'Lenovo'}}
