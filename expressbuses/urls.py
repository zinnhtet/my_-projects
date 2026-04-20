from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('select-buses/', views.select_buses, name='select_buses'),
    path('search-cities/', views.search_cities, name='search_cities'),
    path('select-seats/', views.select_seats, name='select_seats'),
]