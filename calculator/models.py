from django.db import models

# Create your models here.
class Calculator(models.Model):
    number1 = models.FloatField()
    number2 = models.FloatField()
    operation = models.CharField(max_length=10)
    result = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.number1} {self.operation} {self.number2} = {self.result}"