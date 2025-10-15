products = [
    {"name": "Ноутбук", "price": 50000, "quantity": 3},
    {"name": "Мышка", "price": 1500, "quantity": 10},
    {"name": "Клавиатура", "price": 3000, "quantity": 5},
    {"name": "Монитор", "price": 20000, "quantity": 2},
    {"name": "Принтер", "price": 12000, "quantity": 1}
]



for product in products:
    print(f"Товар: {product['name']}, цена: {product['price']}, количество: {product['quantity']}")


total_sum = 0
for product in products:
    total_sum += product['price'] * product['quantity']
print("Общая сумма всех товаров на складе:", total_sum)


low_stock = []
for product in products:
    if product['quantity'] < 3:
        low_stock.append(product['name'])
print("Товары с количеством меньше 3 штук:", low_stock)

for product in products:
    product['quantity'] += 1


print("Обновленная информация о товарах:")
for product in products:
    print(f"Товар: {product['name']}, цена: {product['price']}, количество: {product['quantity']}")
