from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from Admin.serializer import *
import json

# Create your views here.

@api_view(['GET','POST'])
def homepage(request):
 if request.method =="GET":
  return Response({"msg":"Welcome Home"})
 
 if request.method == "POST":
  return Response({"msg":"Welcome Back"})
 
 
@api_view(['POST','GET'])
def district(request):
 if request.method == "GET":
  data = District(tbl_district.objects.all(),many=True)
  return Response(data.data)
 if request.method == "POST":
  data = District(data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Data Inserted."})
  else:
   return Response(data.error)
  

@api_view(['DELETE'])
def deldistrict(request,id):
 if request.method == "DELETE":
  tbl_district.objects.get(id=id).delete()
  return Response({"msg":"Data Deleted.."})
 
@api_view(['PUT','GET'])
def editdistrict(request,id):
 if request.method== "GET":
  data=District(tbl_district.objects.get(id=id))
  return Response(data.data)
 if request.method == "PUT":
  data=District(tbl_district.objects.get(id=id),data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Updated.."})
  else:
   return Response(data.error)
  

@api_view(['DELETE','GET','PUT'])
def handleaction(request,id):
 if request.method == "DELETE":
  tbl_district.objects.get(id=id).delete()
  return Response({"msg":"Data Deleted.."})
 if request.method== "GET":
  data=District(tbl_district.objects.get(id=id))
  return Response(data.data)
 if request.method == "PUT":
  data=District(tbl_district.objects.get(id=id),data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Updated.."})
  else:
   return Response(data.error)
 


@api_view(['POST','GET'])
def category(request):
 if request.method=="GET":
  data=Category(tbl_category.objects.all(),many=True)
  return Response(data.data)
 if request.method=="POST":
  data=Category(data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Data Inserted"})
  


@api_view(['GET','DELETE','PUT'])
def categoryactions(request,id):
 if request.method=="DELETE":
   tbl_category.objects.get(id=id).delete()  
   return Response({"msg":"Data Deleted"})
 
 if request.method=="GET":
  data=Category(tbl_category.objects.get(id=id))
  return Response(data.data)
 
 if request.method=="PUT":
  data=Category(tbl_category.objects.get(id=id),data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Updated"})
 
 else:
  return Response(data.error)
 

@api_view(['POST'])
def AdminInsert(request):
 if request.method=="POST":
  data=Admin(data=request.data)
  if data.is_valid():
   data.save()
  return Response({"msg":"Registration successful"})


@api_view(['GET','POST','PUT','DELETE'])

def Adminactions(request,id):
 if request.method=="DELETE":
  tbl_admin.objects.get(id=id).delete()
  return Response({"msg":"Deleted"})

 if request.method=="GET":
  data=Admin(tbl_admin.objects.get(id=id))
  return Response(data.data)

 if request.method=="PUT":
  data=Admin(tbl_admin.objects.get(id=id),data=request.data)
  if data.is_valid():
   data.save()
  return Response({"msg":"Updated"})
 


@api_view(["POST","GET"])
def place(request):
 if request.method == "GET":
   data=Place(tbl_place.objects.all(),many=True)
   return Response(data.data)
 if request.method == "POST":
  data=Place(data=request.data)
  if data.is_valid():
   data.save()
   return Response({"msg":"Insterted"})
  else:
   return Response(data.error)
   

@api_view(["POST","GET"])
def subcategory(request):
 if request.method=="POST":
  data=Subcategory(data = request.data)
  if data.is_valid():
   data.save()
  return Response({"msg":"Inserted"})
 if request.method=="GET":
  data=Subcategory(tbl_subcategory.objects.all(),many=True)
  return Response(data.data)
 


@api_view(["GET","PUT","DELETE"])
def subcategoryActions(request,id):
 if request.method=="DELETE":
  tbl_subcategory.objects.get(id=id).delete()
  return Response({"msg":"Deleted"})
 if request.method=="GET":
  data=Subcategory(tbl_subcategory.objects.get(id=id))
  return Response(data.data)
 if request.method=="PUT":
  data=Subcategory(tbl_subcategory.objects.get(id=id),data=request.data)
  if data.is_valid():
   data.save()
  return Response({"msg":"updated"})
 else:
  return Response(data.error)
 


 
 


