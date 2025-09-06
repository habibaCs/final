from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="menu_images/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} - ${self.price}"
