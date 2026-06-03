from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from catalog.models import Yarn


def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    total_items = 0

    for yarn_id, quantity in cart.items():
        yarn = get_object_or_404(Yarn, pk=yarn_id)
        subtotal = float(yarn.price) * quantity
        total += subtotal
        total_items += quantity
        cart_items.append({
            'yarn': yarn,
            'quantity': quantity,
            'subtotal': subtotal,
            'id': yarn_id,
        })

    return render(request, 'cart/cart_detail.html', {
        'cart_items': cart_items,
        'total': total,
        'total_items': total_items,
    })


def add_to_cart(request, yarn_id):
    yarn = get_object_or_404(Yarn, pk=yarn_id)
    cart = request.session.get('cart', {})

    if str(yarn_id) in cart:
        cart[str(yarn_id)] += 1
        messages.success(request, f'{yarn.name} добавлен в корзину (теперь {cart[str(yarn_id)]} шт.)')
    else:
        cart[str(yarn_id)] = 1
        messages.success(request, f'{yarn.name} добавлен в корзину')

    request.session['cart'] = cart
    return redirect('cart_detail')


def remove_from_cart(request, yarn_id):
    yarn = get_object_or_404(Yarn, pk=yarn_id)
    cart = request.session.get('cart', {})

    if str(yarn_id) in cart:
        del cart[str(yarn_id)]
        messages.info(request, f'{yarn.name} удалён из корзины')

    request.session['cart'] = cart
    return redirect('cart_detail')


# ===== ОБНОВЛЁННАЯ ФУНКЦИЯ С JSON ОТВЕТОМ =====
def update_cart(request, yarn_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        cart = request.session.get('cart', {})

        if quantity > 0:
            cart[str(yarn_id)] = quantity
        else:
            cart.pop(str(yarn_id), None)

        request.session['cart'] = cart

        # Пересчитываем общую сумму корзины
        total = 0
        total_items = 0
        for yarn_id_item, qty in cart.items():
            yarn = get_object_or_404(Yarn, pk=yarn_id_item)
            total += float(yarn.price) * qty
            total_items += qty

        return JsonResponse({
            'success': True,
            'cart_total': f'{total:.2f}',
            'total_items': total_items
        })

    return JsonResponse({'success': False, 'error': 'Invalid request'})


def clear_cart(request):
    request.session['cart'] = {}
    messages.info(request, 'Корзина очищена')
    return redirect('cart_detail')