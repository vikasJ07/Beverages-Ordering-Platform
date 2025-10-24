from django.contrib import admin
from .models import Item, Order

class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)

class OrderAdmin(admin.ModelAdmin):
    list_display = ('item', 'quantity', 'total_price', 'paid')
    search_fields = ('item__name',)
    list_filter = ('paid',)

admin.site.register(Item, ItemAdmin)
admin.site.register(Order, OrderAdmin)
