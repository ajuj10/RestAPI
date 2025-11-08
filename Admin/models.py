from django.db import models

# Create your models here.

class tbl_district(models.Model):
 district_name=models.CharField(max_length=60)


class tbl_category(models.Model):
 category_name=models.CharField(max_length=60)

class tbl_subcategory(models.Model):
 subcategory_name=models.CharField(max_length=40)
 category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)

class tbl_admin(models.Model):
  name=models.CharField(max_length=30)
  email=models.CharField(max_length=30)
  password=models.CharField(max_length=30)

class tbl_place(models.Model):
 place_name=models.CharField(max_length=50)
 district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)