from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('seller', 'Seller'),
        ('stock_manager', 'Stock Manager'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='stock_manager')


class Component(models.Model):
    name = models.CharField(max_length=255)
    part_no = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=100)
    stock = models.IntegerField(default=0)
    status = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    seller = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='components')
    alternatives = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.name} ({self.part_no})"


class Order(models.Model):
    order_id = models.CharField(max_length=50, unique=True)
    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    component = models.ForeignKey(Component, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    status = models.CharField(max_length=50, default='Pending')
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.order_id


class StockRequest(models.Model):
    request_id = models.CharField(max_length=50, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    component = models.ForeignKey(Component, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    status = models.CharField(max_length=50, default='Pending')
    remarks = models.TextField(blank=True)

    def __str__(self):
        return self.request_id
