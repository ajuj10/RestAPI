from rest_framework import serializers
from Admin.models import *


class District(serializers.ModelSerializer):
 class Meta:
  model = tbl_district
  fields = '__all__'


class Category(serializers.ModelSerializer):
 class Meta:
  model=tbl_category
  fields='__all__'

class Subcategory(serializers.ModelSerializer):
 CategoryData=Category(source="category",read_only=True)
 class Meta:
  model=tbl_subcategory
  fields='__all__'



class Admin(serializers.ModelSerializer):
 class Meta:
  model=tbl_admin
  fields='__all__'


class Place(serializers.ModelSerializer):
 DistrictData = District(source="district",read_only=True)
 class Meta:
  model=tbl_place
  fields = '__all__'


class Login(serializers.Serializer):
 email = serializers.CharField(max_length=50)
 password = serializers.CharField(max_length=50)