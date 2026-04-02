from rest_framework import serializers
from reporting.models import Order

class OrderSerializer(serializers.ModelSerializer):


    class Meta:
        # Model Class to be used
        model = Order
        # fields to be serialized
        fields = ['id', 'amount', 'description', 'created_time']

