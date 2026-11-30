def generate_cart_text(cart_items):
    '''Список товаров в корзине'''
    if not cart_items:
        return 'empty cart'

    text = 'cart content: \n'
    total = 0.0

    for item in cart_items:
        subtotal = float(item['final_price'])
        total += subtotal

        text += (
            f'{item['product_name']} -'
            f'{item['quantity']} шт.' 
            f'{subtotal:.2f} ₽'
        )
    text += f'Итого: {total:.2f} ₽'
    return text