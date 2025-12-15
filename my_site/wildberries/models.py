from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator (15),MaxValueValidator(80)],
                                           null=True,blank=True)
    phone_number = PhoneNumberField()
    STATUS_CHOICES=(
        ('gold','gold'),
        ('silver','silver'),
        ('bronth','bronth'),
        ('simple','simple'),
    )
    status = models.CharField(max_length=32,choices=STATUS_CHOICES,default='simple')
    avatar = models.ImageField(upload_to='avatar/')

    def __str__(self):
        return f'{self.first_name}-{self.last_name}'


class Category(models.Model):
    category_image = models.ImageField(upload_to='photo_category')
    category_name = models.CharField(max_length=32,unique=True)

    def __str__(self):
        return self.category_name



class SubCategory(models.Model):
    subcategory_name = models.CharField(max_length=32,unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='category_sub')
    def __str__(self):
        return self.subcategory_name


class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.PositiveIntegerField()
    article = models.PositiveSmallIntegerField(unique=True)
    description = models.TextField()
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='product_subcategory')
    product_video = models.FileField(upload_to='product_video/')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product_name}, {self.subcategory}'



class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_photo')
    image = models.ImageField(upload_to='product_image/')



class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_review')
    rating = models.PositiveSmallIntegerField(choices =[(i,str(i)) for i in range(1,6)],
                                              null=True,blank=True)
    text = models.TextField(null=True,blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}-{self.product}'



class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)



class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)


def __str__(self):
    return f'{self.product},{self.quantity}'
