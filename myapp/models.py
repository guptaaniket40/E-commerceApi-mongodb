from django.db import models
from mongoengine import (
    Document,
    StringField,
    IntField,
    FloatField,
    DateTimeField,
    ReferenceField,
    ListField
)
import datetime

#create views here


# PRODUCT
class Product(Document):
    name = StringField(required=True, max_length=200)
    description = StringField()
    price = IntField()
    created_at = DateTimeField(default=datetime.datetime.utcnow)

    def __str__(self):
        return self.name


# CART
class Cart(Document):
    created_at = DateTimeField(default=datetime.datetime.utcnow)


# CART ITEM
class CartItem(Document):
    cart = ReferenceField(Cart)
    product = ReferenceField(Product)
    quantity = IntField(default=1)


# ORDER
class Order(Document):
    cart = ReferenceField(Cart)
    total_amount = FloatField()
    status = StringField(default="pending")


# PAYMENT
class Payment(Document):
    order = ReferenceField(Order)
    payment_status = StringField(default="success")
