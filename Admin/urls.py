from django.urls import path
from . import views

app_name = 'Admin'  

urlpatterns = [
   
   path('Homepage/',views.homepage,name="Homepage"),
   path('district/',views.district,name="district"),
   path('deldistrict/<int:id>',views.deldistrict,name="deldistrict"),
   path('editdistrict/<int:id>',views.editdistrict,name="editdistrict"),
   path('handleaction/<int:id>',views.handleaction,name="handleaction"),
   path('category/',views.category,name="category"),
   path('categoryactions/<int:id>',views.categoryactions,name="categoryactions"),
   path('AdminInsert/',views.AdminInsert,name="AdminInsert"),
   path('Adminactions/<int:id>',views.Adminactions,name="Adminactions"),

   path('place/',views.place,name="place"),
   path('subcategory/',views.subcategory,name="subcategory"),
   path('subcategoryActions/<int:id>',views.subcategoryActions,name="subcategoryActions"),

]