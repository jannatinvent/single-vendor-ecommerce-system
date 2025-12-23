from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

@login_required
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    cart[product_id] = cart.get(product_id, 0) + 1
    request.session['cart'] = cart

    return redirect('cart:detail')


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    cart[product_id] = cart.get(product_id, 0) + 1
    request.session['cart'] = cart

    return redirect('cart:detail')


def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(request, 'cart/cart_detail.html', {
        'cart_items': cart_items,
        'total': total,
    })

@require_POST
def update_cart(request, product_id):
    cart = request.session.get('cart', {})

    # Get quantity from form
    quantity = int(request.POST.get('quantity', 1))

    if quantity > 0:
        cart[str(product_id)] = quantity
    else:
        # Remove item if quantity is zero
        if str(product_id) in cart:
            del cart[str(product_id)]

    request.session['cart'] = cart
    return redirect('cart:detail')