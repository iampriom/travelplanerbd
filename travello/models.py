
from django.db import models
from django.contrib.auth.models import User

# Simple Favorite model
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    destination = models.ForeignKey('Destination', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'destination')

# Create your models here.

class Destination(models.Model):
    Name=models.CharField(max_length=100)
    Desc=models.TextField()
    price=models.IntegerField()
    offer=models.BooleanField(default=False)
    Image=models.ImageField(upload_to='pics')


# Attraction model
class Attraction(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='attractions')
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='pics/attractions', blank=True, null=True)
    opening_hours = models.CharField(max_length=100, blank=True)
    entry_fee = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)

# Hotel model
class Hotel(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='hotels')
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='pics/hotels', blank=True, null=True)

# Transport model
class Transport(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='transports')
    type = models.CharField(max_length=50)  # e.g., Bus, Train, Taxi
    provider = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    info = models.TextField(blank=True)

# Review model
class Review(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='reviews')
    user = models.CharField(max_length=100)  # Replace with ForeignKey to User for real app
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

# Itinerary model
class Itinerary(models.Model):
    user = models.CharField(max_length=100)  # Replace with ForeignKey to User for real app
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='itineraries')
    title = models.CharField(max_length=100)
    details = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)