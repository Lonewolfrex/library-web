from django.db import migrations
from django.contrib.auth.models import User

def seed_initial_data(apps, schema_editor):
    Book = apps.get_model('api', 'Book')
    
    books_data = [
        {'title': 'Django for Professionals', 'isbn': '9781234567890', 'author': 'William Vincent', 
         'category': 'Django', 'condition': 'New', 'price': 35.99, 'stock_quantity': 10},
    ]
    
    for book_data in books_data:
        Book.objects.get_or_create(isbn=book_data['isbn'], defaults=book_data)

class Migration(migrations.Migration):
    dependencies = [('api', '0001_initial')]
    
    operations = [migrations.RunPython(seed_initial_data)]
