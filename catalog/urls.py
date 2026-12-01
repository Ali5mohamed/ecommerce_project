
from django.urls import path 
from . import views
urlpatterns = [
    
    path("" , views.Homeviews.as_view(), name='home'),
    path("category/<int:pk>/" , views.Categorypage.as_view() , name='categorypage'),
    path("categorys/" , views.Categorypage.as_view() , name='categorys'),
    path("productlist/" , views.Productlist.as_view() , name="productlist")
]
