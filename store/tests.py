from django.test import TestCase

from .models import Cart, CartItem, Customer, Product


class CartModelTests(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(name='Иван', email='ivan@example.com')
        self.cart = Cart.objects.create(customer=self.customer)
        self.p1 = Product.objects.create(name='Книга', price=500)
        self.p2 = Product.objects.create(name='Ручка', price=50)
        CartItem.objects.create(cart=self.cart, product=self.p1, quantity=2)
        CartItem.objects.create(cart=self.cart, product=self.p2, quantity=3)

    def test_total_quantity(self):
        self.assertEqual(self.cart.total_quantity(), 5)

    def test_total_price(self):
        self.assertEqual(self.cart.total_price(), 1150)

    def test_subtotal(self):
        item = self.cart.items.get(product=self.p1)
        self.assertEqual(item.subtotal(), 1000)
