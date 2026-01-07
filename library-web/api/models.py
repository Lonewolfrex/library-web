from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50, default='General')
    condition = models.CharField(max_length=20, choices=[('New', 'New'), ('Used', 'Used')])
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock_quantity = models.IntegerField(default=0)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.author}"

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('rent', 'Rent'), ('sell', 'Sell'), ('buy', 'Buy'),
        ('exchange', 'Exchange'), ('donate', 'Donate')
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'), ('completed', 'Completed'), ('cancelled', 'Cancelled')
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    quantity = models.IntegerField(default=1)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    timestamp = models.DateTimeField(default=timezone.now)
    notes = models.TextField(blank=True)

    class Meta:
        abstract = True

class RentTransaction(Transaction):
    due_date = models.DateField()
    late_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)

class SellTransaction(Transaction):
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)

class BuyTransaction(Transaction):
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_address = models.TextField()

class ExchangeTransaction(Transaction):
    offered_book_isbn = models.CharField(max_length=13)
    received_book_isbn = models.CharField(max_length=13)

class DonateTransaction(Transaction):
    donation_value = models.DecimalField(max_digits=10, decimal_places=2)
    bulk_donation = models.BooleanField(default=False)
    tax_receipt_requested = models.BooleanField(default=False)
