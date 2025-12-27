from django.db import models

# Create your models here.

class Form(models.Model):
   email=models.EmailField()
   password=models.CharField(max_length=100)
  

class Signinform(models.Model):
   username=models.CharField(max_length=100)
   email=models.EmailField()
   password=models.CharField(max_length=100)
   def __str__(self):
      return 'From ' + self.username + 'Email '+ self.email 