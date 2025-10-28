from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=10, blank=True)
    isBuyer = models.BooleanField(default=True)
    first_name = models.CharField(max_length=30, blank=False)
    last_name = models.CharField(max_length=30, blank=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Apartment(models.Model):
    id = models.AutoField(primary_key=True)
    city = models.CharField(max_length=20)
    neighborhood = models.CharField(max_length=20)
    street = models.CharField(max_length=20)
    numRooms = models.IntegerField()
    price = models.IntegerField()
    isMediation = models.BooleanField()
    brokerageFree = models.IntegerField()
    status = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    floor = models.IntegerField()

    def __str__(self):
        return f"id:{self.id} sallerName:{self.user.first_name} {self.user.last_name}"

class Image(models.Model):
    id = models.AutoField(primary_key=True)
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='picture/', blank=True, null=True)

    def __str__(self):
        return f"id:{self.id} apartment:{self.apartment} url:{self.image.url}"

class Apply(models.Model):
    id = models.AutoField(primary_key=True)
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE)
    message = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"apartment:{self.apartment} message:{self.message}"