from django.contrib import admin
from .models import User, Component, Order, StockRequest

admin.site.register(User)
admin.site.register(Component)
admin.site.register(Order)
admin.site.register(StockRequest)
