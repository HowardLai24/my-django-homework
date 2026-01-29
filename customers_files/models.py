from django.db import models

class CustomerRecord(models.Model):
    # We use Customer_id as the primary key if it's unique, or let Django create an 'id'
    customer_id = models.CharField(max_length=20, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    bill_id = models.CharField(max_length=20, null=True, blank=True)
    bill_amount = models.FloatField(null=True, blank=True)
    payment_effected = models.CharField(max_length=1, default='N')
    incomplete_entity = models.CharField(max_length=1, default='N')
    product_id = models.CharField(max_length=20, null=True, blank=True)
    product_name = models.CharField(max_length=200, null=True, blank=True)
    units_purchased = models.IntegerField(null=True, blank=True)
    telephone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.customer_id} - {self.last_name}"
from django.db import models

# Create your models here.
