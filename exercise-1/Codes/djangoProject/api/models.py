from django.db import models
from django_cryptography.fields import encrypt

class User(models.Model):
    email = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    national_ID= encrypt(models.CharField(max_length=10))
    ip= models.CharField(max_length=15)
    image1 = models.CharField()
    image2 = models.CharField()
    state = models.CharField(max_length=10,default='check')

    def __str__(self):
        return f'{self.email},{self.last_name},{self.national_ID},{self.ip},' \
               f'{self.image1},{self.image2},{self.state}'
