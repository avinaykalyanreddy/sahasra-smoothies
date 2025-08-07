from django.db import models

class Smoothie(models.Model):

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6,decimal_places=2)

    description = models.TextField()

    image = models.TextField(default="https://t4.ftcdn.net/jpg/06/74/45/59/360_F_674455964_Z6PxA5BGbFW16pYtg6hYamgKWTsaWZJM.jpg")

    def __str__(self):

        return f"{self.name}"

class UserDetails(models.Model):





    user_name = models.CharField(max_length=50)

    user_email = models.EmailField()

    user_address = models.TextField()

    user_order_complete = models.BooleanField(default=False)

    def __str__(self):
        return self.user_name

class OrderDetails(models.Model):

    user = models.ForeignKey(UserDetails, on_delete=models.CASCADE, related_name='orders')


    smoothie_id = models.IntegerField()
    smoothie_name = models.CharField(max_length=50)

    smoothie_price = models.DecimalField(max_digits=6, decimal_places=2)

    smoothie_quantity = models.IntegerField()

    smoothie_total = models.DecimalField(max_digits=6, decimal_places=2)

    smoothie_order_complete = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.smoothie_name} (User: {self.user.user_name})"





