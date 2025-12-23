from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart:detail')

    cart_items = []
    total = 0
    stock_error = []

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)

        if quantity > product.stock:
            stock_error.append(f"{product.name} only has {product.stock} in stock.")
            quantity = product.stock  # optional: adjust to max stock

        subtotal = product.price * quantity
        cart_items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
        total += subtotal

    if stock_error:
        return render(request, 'orders/checkout.html', {
            'cart_items': cart_items,
            'total': total,
            'stock_error': stock_error
        })

    if request.method == 'POST':
        order = Order.objects.create(user=request.user, total_amount=total)
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['product'].price
            )
            # reduce stock
            item['product'].stock -= item['quantity']
            item['product'].save()

        request.session['cart'] = {}  # empty cart
        return redirect('orders:success')

    return render(request, 'orders/checkout.html', {'cart_items': cart_items, 'total': total})

@login_required
def order_success(request):
    return render(request, 'orders/success.html')

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    # Calculate subtotal and total items
    for order in orders:
        total_items = 0
        for item in order.items.all():  
            item.subtotal = item.price * item.quantity
            total_items += item.quantity
        order.total_items = total_items

    return render(request, 'orders/my_orders.html', {'orders': orders})
