from rest_framework import serializers
from Guest.models import *
from Admin.serializer import *


class Register(serializers.ModelSerializer):
 PlaceData = Place(source="place",read_only=True)
 class Meta:
  model = tbl_user
  fields = '__all__'

class Login(serializers.Serializer):
 email = serializers.CharField(max_length=50)
 password = serializers.CharField(max_length=50)