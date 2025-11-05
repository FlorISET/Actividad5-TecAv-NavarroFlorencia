from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'total', 'status')  # Muestra estas columnas
    list_filter = ('status',)                      # Filtro por estado
    search_fields = ('order_id', 'status')         # Buscador