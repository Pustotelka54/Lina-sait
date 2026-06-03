from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from catalog.models import Yarn


def order_create(request):
    cart = request.session.get('cart', {})

    if not cart:
        messages.warning(request, 'Корзина пуста')
        return redirect('cart_detail')

    if request.method == 'POST':
        # Получаем данные из формы
        delivery_method = request.POST.get('delivery_method')
        payment_method = request.POST.get('payment_method')

        # Создаём заказ
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get('full_name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email', ''),
            address=request.POST.get('address') if delivery_method == 'courier' else '',
            delivery_method=delivery_method,
            payment_method=payment_method,
            comment=request.POST.get('comment', ''),
        )

        total = 0
        for yarn_id, quantity in cart.items():
            yarn = Yarn.objects.get(pk=yarn_id)
            subtotal = float(yarn.price) * quantity
            total += subtotal
            OrderItem.objects.create(
                order=order,
                yarn=yarn,
                price=yarn.price,
                quantity=quantity,
            )

        order.total = total
        order.save()

        # Очищаем корзину
        request.session['cart'] = {}

        messages.success(request, f'Заказ #{order.id} успешно оформлен!')
        return render(request, 'orders/order_created.html', {'order': order})

    # GET запрос - показываем форму
    cart_items = []
    total = 0
    for yarn_id, quantity in cart.items():
        yarn = Yarn.objects.get(pk=yarn_id)
        subtotal = float(yarn.price) * quantity
        total += subtotal
        cart_items.append({
            'yarn': yarn,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(request, 'orders/order_create.html', {
        'cart_items': cart_items,
        'total': total,
    })