from django.shortcuts import render
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from Admin.serializer import *
from Guest.serializer import *
import json
# Create your views here.

@api_view(["POST","GET"])
def register(request):
 if request.method=="POST":
  data=Register(data = request.data)
  if data.is_valid():
   data.save()
  return Response({"msg":"Inserted"})
 if request.method=="GET":
  data=Register(tbl_user.objects.all(),many=True)
  return Response(data.data)
 
@api_view(["POST"])
def login(request):
 if request.method == "POST":
  data = Login(data=request.data)
  if data.is_valid():
    email = data.validated_data['email']
    password = data.validated_data['password']

    usercount=tbl_user.objects.filter(email=email ,password=password).count()
    admincount=tbl_admin.objects.filter(email=email,password=password).count()
    if usercount > 0:
     user=tbl_user.objects.get(email=email ,password=password)
     token = {"userid":user.id}
     return Response({"msg":"Login Successfull..","token":token}) 
    
    elif admincount>0:
     admin=tbl_admin.objects.get(email=email,password=password)
     token={"adminid":admin.id}
     return Response({"msg":"Login successfull","token":token})
    else:
     return Response({"msg":"Invalid Cred"})
  else:
   return Response(data.errors)