from django.db import models

# Create your models here.
class User_RegistrationDb(models.Model):
    Username=models.CharField(max_length=100,null=True,blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True,unique=True)
    Password = models.CharField(max_length=100, null=True, blank=True)
    Confirm_Password = models.CharField(max_length=100, null=True, blank=True)

class ContactDb(models.Model):
    Name=models.CharField(max_length=100,null=True,blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)
    Phone=models.TextField(null=True,blank=True)
    Subject=models.CharField(max_length=100,null=True,blank=True)
    Message=models.CharField(max_length=100,null=True,blank=True)

class CartDb(models.Model):
    Username = models.CharField(max_length=100,null=True,blank=True)
    Product = models.CharField(max_length=100,null=True,blank=True)
    Quantity = models.IntegerField(null=True,blank=True)
    Price = models.IntegerField(null=True, blank=True)
    Total_Price = models.IntegerField(null=True, blank=True)

class CheckoutDb(models.Model):
    Fullname = models.CharField(max_length=100,null=True,blank=True)
    Email=models.EmailField(max_length=100,null=True,blank=True)
    Mobile=models.IntegerField(null=True,blank=True)
    Place=models.CharField(max_length=100,null=True,blank=True)
    Address=models.CharField(max_length=100,null=True,blank=True)
    Pincode=models.IntegerField(null=True,blank=True)
    Message=models.CharField(max_length=100,null=True,blank=True)
    Total_Amount=models.IntegerField(max_length=100,null=True,blank=True)
    Username=models.CharField(max_length=100,null=True,blank=True)
