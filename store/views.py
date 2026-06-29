from django.shortcuts import render

from .models import Cart


def cart_list(request):
    carts = Cart.objects.select_related('customer').prefetch_related('items__product')
    return render(request, 'store/cart_list.html', {'carts': carts})
