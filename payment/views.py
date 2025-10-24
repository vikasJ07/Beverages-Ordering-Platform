from django.shortcuts import render, redirect
from .models import Item, Order
from .forms import SearchForm
from django.http import JsonResponse, HttpResponseBadRequest
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt

# authorize razorpay client with API Keys.
razorpay_client = razorpay.Client(
    auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))

def homepage(request):
    query = request.GET.get('q')
    if query:
        items = Item.objects.filter(name__icontains=query)
    else:
        items = Item.objects.all()

    search_form = SearchForm()
    return render(request, 'index.html', {'items': items, 'search_form': search_form, 'query': query})


def add_to_cart(request):
    if request.method == "POST":
        item_id = int(request.POST.get("item_id"))
        quantity = int(request.POST.get("quantity"))
        item = Item.objects.get(id=item_id)
        total_price = item.price * quantity
        order = Order(item=item, quantity=quantity, total_price=total_price)
        order.save()
        request.session['order_id'] = order.id
    return redirect('cart')


def remove_from_cart(request, order_id):
    order = Order.objects.get(id=order_id, paid=False)
    order.delete()
    return redirect('cart')


def update_cart_quantity(request):
    if request.method == "POST":
        item_id = int(request.POST.get("item_id"))
        action = request.POST.get("action")
        order = Order.objects.get(id=item_id, paid=False)

        if action == "increase":
            order.quantity += 1
        elif action == "decrease" and order.quantity > 1:
            order.quantity -= 1

        order.total_price = order.item.price * order.quantity
        order.save()

        # Calculate the new total
        orders = Order.objects.filter(paid=False)
        new_total = sum(order.total_price for order in orders)

        return JsonResponse({
            "new_quantity": order.quantity,
            "new_price": order.total_price,
            "new_total": new_total,
        })


def cart_page(request):
    orders = Order.objects.filter(paid=False)
    total = sum(order.total_price for order in orders)
    return render(request, 'cart.html', {'cart_items': orders, 'total': total})


def initiate_payment(request):
    # Calculate the total amount in paise
    orders = Order.objects.filter(paid=False)
    total_amount = float(sum(order.total_price for order in orders) * 100)

    # Create a Razorpay Order
    razorpay_order = razorpay_client.order.create(
        dict(amount=total_amount, currency="INR", payment_capture='0')
    )

    # Pass details to the payment template
    context = {
        'razorpay_order_id': razorpay_order['id'],
        'razorpay_merchant_key': settings.RAZOR_KEY_ID,
        'razorpay_amount': total_amount,
        'currency': "INR",
        'callback_url': 'paymenthandler/',
    }
    return render(request, 'payment.html', context)


@csrf_exempt
def paymenthandler(request):
    """Handles Razorpay payment success or failure."""
    if request.method == "POST":
        try:
            # Extract payment details from POST data
            payment_id = request.POST.get('razorpay_payment_id', '')
            razorpay_order_id = request.POST.get('razorpay_order_id', '')
            signature = request.POST.get('razorpay_signature', '')

            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }

            # Verify payment signature
            result = razorpay_client.utility.verify_payment_signature(params_dict)

            if result is not None:
                try:
                    # Capture the payment
                    razorpay_client.payment.capture(payment_id, int(request.POST['razorpay_amount']))

                    # Mark all unpaid orders as paid
                    unpaid_orders = Order.objects.filter(paid=False)
                    for order in unpaid_orders:
                        order.paid = True
                        order.payment_id = payment_id
                        order.save()

                    return render(request, 'paymentsuccess.html')

                except Exception as e:
                    print(f"Error capturing payment: {e}")
                    return render(request, 'paymentfail.html')

            else:
                return render(request, 'paymentfail.html')

        except Exception as e:
            print(f"Error verifying payment: {e}")
            return HttpResponseBadRequest()

    return HttpResponseBadRequest()