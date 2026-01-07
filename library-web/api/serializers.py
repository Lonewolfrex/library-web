from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Book, RentTransaction, SellTransaction, BuyTransaction, ExchangeTransaction, DonateTransaction

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class RentTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RentTransaction
        fields = '__all__'

class SellTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellTransaction
        fields = '__all__'

class BuyTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = BuyTransaction
        fields = '__all__'

class ExchangeTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExchangeTransaction
        fields = '__all__'

class DonateTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonateTransaction
        fields = '__all__'
