cache = {}

database = {
    1: {"name": "Laptop", "price": 1200}
}

def get_product(product_id):
    if product_id in cache:
        print("FROM CACHE")
        return cache[product_id]

    print("FROM DB")

    product = database[product_id]

    cache[product_id] = product

    return product

def update_product(product_id, data):
    database[product_id] = data

    if product_id in cache:
        del cache[product_id]

print(get_product(1))
print(get_product(1))

update_product(1, {
    "name": "Gaming Laptop",
    "price": 2000
})

print(get_product(1))
