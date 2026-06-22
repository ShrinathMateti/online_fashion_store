from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name=models.CharField(max_length=200)
    
    class Meta:
        verbose_name_plural = "Categories"
    
    
    def __str__(self):
        return self.name
    
    
class Product(models.Model):
    title=models.CharField(max_length=200)
    price=models.DecimalField(default=0,decimal_places=2,max_digits=10)
    size=models.CharField(max_length=200,default='M')
    category = models.ForeignKey(Category,on_delete=models.CASCADE,default=1)
    detail = models.TextField(max_length=200,default='',blank=True,null=True)
    image = models.FileField(upload_to='products/')
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0,decimal_places=2,max_digits=10)


    def __str__(self):
        return self.title

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.product.title} - {self.quantity}"

    
        