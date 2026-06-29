from django.contrib import admin
from django.utils.html import format_html

from .models import Cart, CartItem, Customer, Product


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    ordering = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'in_stock')
    list_filter = ('in_stock',)
    search_fields = ('name',)
    list_editable = ('price', 'in_stock')
    ordering = ('name',)


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1
    autocomplete_fields = ('product',)
    readonly_fields = ('subtotal_display',)

    @admin.display(description='Сумма')
    def subtotal_display(self, obj):
        if obj.pk:
            return f'{obj.subtotal():.0f} ₽'
        return '—'


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'active_badge', 'total_quantity_display', 'total_price_display', 'created_at')
    list_filter = ('is_active', 'status', 'created_at')
    search_fields = ('customer__name', 'customer__email')
    date_hierarchy = 'created_at'
    inlines = (CartItemInline,)
    readonly_fields = ('total_quantity_display', 'total_price_display', 'created_at')
    fieldsets = (
        (None, {
            'fields': ('customer', 'status', 'is_active', 'created_at'),
        }),
        ('Итоги по корзине', {
            'fields': ('total_quantity_display', 'total_price_display'),
        }),
    )

    @admin.display(description='Активность')
    def active_badge(self, obj):
        if obj.is_active:
            color, bg, text = '#1f7a3d', '#e1f5e6', 'Активна'
        else:
            color, bg, text = '#9a2a2a', '#f8e0e0', 'Неактивна'
        return format_html(
            '<span style="padding:2px 10px;border-radius:10px;'
            'background:{};color:{};font-weight:600;">{}</span>',
            bg, color, text,
        )

    @admin.display(description='Единиц товара')
    def total_quantity_display(self, obj):
        return obj.total_quantity()

    @admin.display(description='Итоговая стоимость')
    def total_price_display(self, obj):
        return f'{obj.total_price():.0f} ₽'

    class Media:
        js = ('store/cart_admin.js',)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity', 'subtotal')
    list_filter = ('cart__status',)
    search_fields = ('product__name', 'cart__customer__name')

    @admin.display(description='Сумма')
    def subtotal(self, obj):
        return f'{obj.subtotal():.0f} ₽'
