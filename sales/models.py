

from django.db import models

# Create your models here.
class Customer(models.Model):
    customer_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'customers'

    def __str__(self):
        return self.name

class Order(models.Model):
    order_id = models.IntegerField(primary_key=True)
    customer = models.ForeignKey(Customer, db_column='customer_id',
                                 on_delete=models.DO_NOTHING)
    order_date = models.DateField()

    class Meta:
        managed = False
        db_table = 'orders'

    def __str__(self):
        return f"Order {self.order_id}"

class OrderItem(models.Model):
    item_id = models.IntegerField(primary_key=True)
    order = models.ForeignKey(Order, db_column='order_id',
                              on_delete=models.DO_NOTHING)
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'order_items'

    @property
    def line_total(self):
        return self.quantity * self.price# Create your models here.
