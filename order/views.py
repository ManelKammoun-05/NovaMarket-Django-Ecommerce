from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from cart.cart import Cart
from django.contrib.auth.decorators import login_required

@login_required
def start_order(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        zipcode = request.POST.get('zipcode')
        place = request.POST.get('place')
        phone = request.POST.get('phone')

        order = Order.objects.create(
            user=request.user,
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address=address,
            zipcode=zipcode,
            place=place
        )

        cart = Cart(request)

        for item in cart:
            product = item['product']
            quantity = int(item['quantity'])

            OrderItem.objects.create(
                order=order,
                product=product,
                price=product.price,
                quantity=quantity
            )

        cart.clear()
        return redirect(
            'payment_success',
            order_id=order.id
        )


    return redirect('cart')

@login_required
def payment_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )
    
    if not order.paid:
        order.paid = False
        order.paid_amount = order.get_total_price()
        order.save()

    return render(
        request,
        'cart/payment_success.html',
        {
          'order': order
        }
    )
