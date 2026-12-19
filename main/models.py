from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.name}--{self.country}'

class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE , related_name='cars')
    model = models.CharField(max_length=255)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to='cars/', blank= True)

    def __str__(self):
        return f'{self.model}--{self.year}--{self.price}'
