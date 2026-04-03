from rest_framework import serializers
from reporting.models import Category, Customer, Order, Product, Supplier

"""
Serializer for the Order model.

Implements 'Dynamic Depth' by overriding to_representation to provide
full detail for Customer and Product objects on read operations.

Features:
- Write Path: Accepts flat IDs for 'customer' and 'product' (Simplified POST/PUT).
- Read Path: Dynamically injects CustomerSerializer and ProductSerializer
  to provide full object details in JSON responses.
- Scope: Includes standard shipping logistics and order metadata.
"""
class OrderSerializer(serializers.ModelSerializer):

    class Meta:
        # Model Class to be used
        model = Order
        # fields to be serialized
        fields = ['id', 
                  'customer', 
                  'product', 
                  'order_date',
                  'required_date',
                  'shipped_name',
                  'shipped_address',
                  'shipped_postal_code',
                  'shipped_city',
                  'shipped_country'
                  ]

    def to_representation(self, instance):
        self.fields['customer'] = CustomerSerializer(read_only=True)
        self.fields['product'] = ProductSerializer(read_only=True)
        return super(OrderSerializer, self).to_representation(instance)

class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        # Model Class to be used
        model = Customer
        # fields to be serialized
        fields = ['id', 
                  'first_name', 
                  'last_name', 
                  'gender',
                  'phone',
                  'email',
                  'title',
                  'address',
                  'postal_code',
                  'city',
                  'region',
                  'country'
                  ]

class SupplierSerializer(serializers.ModelSerializer):

    class Meta:
        # Model Class to be used
        model = Supplier
        # fields to be serialized
        fields = ['id', 
                  'company_name', 
                  'contact_name', 
                  'contact_title',
                  'address',
                  'postal_code',
                  'city',
                  'region',
                  'country',
                  'phone',
                  'email',
                  'webpage'
                  ]

""" 
Serializer for the Product model. 
Handles standard CRUD serialization via ModelSerializer, but overrides 
'to_representation' to provide "Nested Depth" on read operations. 
Behavior: 
- POST/PUT/PATCH: Accepts integer IDs for 'category' and 'supplier' (flat). 
- GET: Returns full serialized objects for 'category' and 'supplier' (nested).
""" 
class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        # Model Class to be used
        model = Product
        # fields to be serialized
        fields = ['id', 
                  'product_name', 
                  'supplier', 
                  'category',
                  'unit_price',
                  'units_in_stock',
                  'units_on_order'
                  ]

    def to_representation(self, instance):
        self.fields['category'] = CategorySerializer(read_only=True)
        self.fields['supplier'] = SupplierSerializer(read_only=True)
        return super(ProductSerializer, self).to_representation(instance)
    


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        # Model Class to be used
        model = Category
        # fields to be serialized
        fields = ['id', 
                  'name', 
                  'description'
                  ]