from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    category_name=models.CharField(max_length=100,null=True,blank=True)
    description = models.TextField(max_length=100, null=True, blank=True)
    category_img = models.ImageField(upload_to='image',null=True, blank=True)

class ProductDb(models.Model):
    categoryName=models.CharField(max_length=100,null=True,blank=True)
    product_name = models.CharField(max_length=100, null=True, blank=True)
    price=models.IntegerField(null=True,blank=True)
    short_description = models.TextField(max_length=100, null=True, blank=True)
    long_description = models.TextField(max_length=100, null=True, blank=True)
    brand = models.CharField(max_length=100, null=True, blank=True)
    product_img1 = models.ImageField(upload_to=' product images',null=True, blank=True)
    product_img2 = models.ImageField(upload_to=' product images', null=True, blank=True)
    product_img3 = models.ImageField(upload_to=' product images', null=True, blank=True)


