# Module 05.4 — Collections: Dictionaries

## EXERCISE 60 - Iteration
def products_data(products):
    products_names = []
    for name in products:
        products_names.append(name)

    prices = []
    total_value = 0
    for price in products.values():
        prices.append(price)
        total_value += price

    most_pricey = 0
    most_pricey_product = ()
    for product, price in products.items():
        if price > most_pricey:
            most_pricey = price
            most_pricey_product = (product, price)

    return dict(products_names = products_names, prices = prices, total_value = total_value, most_pricey = most_pricey_product)
