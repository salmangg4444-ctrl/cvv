from django.db import models

class Book(models.Model):
    title = models.TextField()
    description = models.TextField()
    data = models.DateField()
    price = models.IntegerField()

class PhotoBook(models.Model):
    title = models.CharField(max_length=15)
    photo = models.ImageField(upload_to='media/')
