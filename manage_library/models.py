from django.db import models
from django.utils.translation import gettext_lazy as _




class Category (models.Model):
    name=models.CharField(max_length=50,null=False)
    def __str__(self):
        return self.name




class Book (models.Model):
    class BookStatus(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        RENTAL = 'rental', 'Rental'
        SOLD = 'sold', 'Sold'

    name_book=models.CharField(max_length=50,null=False)
    name_author=models.CharField(max_length=50,null=False)
    photo_book=models.ImageField(upload_to='photos',null=True,blank=True)
    photo_author=models.ImageField(upload_to='photos',null=True,blank=True)
    price=models.DecimalField(max_digits=5,decimal_places=2)
    retal_price_day = models.DecimalField(max_digits=5,decimal_places=2)
    active=models.BooleanField(default=True)
    status=models.CharField(max_length=50,choices=BookStatus.choices)
    # في class Book داخل models.py
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='books'  # <-- هذا هو السطر الذي يحل المشكلة
    )
    def __str__(self):
        return self.name_book
    





class Notification(models.Model):
    message=models.CharField(max_length=200)
    created_at=models.DateTimeField(auto_now_add=True)
    is_read=models.BooleanField(default=True)
    
    def __str__(self):
        return self.message