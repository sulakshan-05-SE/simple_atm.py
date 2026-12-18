# pos_logic.py

cart = []

def add_to_cart(product_name, quantity, price):
    total = quantity * price
    cart.append({
        'product': product_name,
        'quantity': quantity,
        'price': price,
        'total': total
    })

def show_cart():
    for item in cart:
        print(f"{item['product']} x{item['quantity']} = Rs. {item['total']}")
 