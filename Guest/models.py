from django.db import models
from  Admin.models import *

# Create your models here.


class tbl_user(models.Model):
  name=models.CharField(max_length=30)
  email=models.CharField(max_length=30)
  contact=models.CharField(max_length=50)
  address=models.CharField(max_length=100)
  photo=models.FileField(upload_to='Assets/UserImages')
  place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
  password=models.CharField(max_length=30)