from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .models import Book, RentTransaction, SellTransaction, BuyTransaction, ExchangeTransaction, DonateTransaction
from .serializers import (
    UserSerializer, BookSerializer, RentTransactionSerializer,
    SellTransactionSerializer, BuyTransactionSerializer,
    ExchangeTransactionSerializer, DonateTransactionSerializer
)

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.filter(available=True)
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

class TransactionViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'])
    def rent(self, request):
        serializer = RentTransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def sell(self, request):
        serializer = SellTransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def buy(self, request):
        serializer = BuyTransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def exchange(self, request):
        serializer = ExchangeTransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def donate(self, request):
        serializer = DonateTransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def my_transactions(self, request):
        transactions = RentTransaction.objects.filter(user=request.user) | \
                     SellTransaction.objects.filter(user=request.user) | \
                     BuyTransaction.objects.filter(user=request.user) | \
                     ExchangeTransaction.objects.filter(user=request.user) | \
                     DonateTransaction.objects.filter(user=request.user)
        return Response({'count': transactions.count()})
