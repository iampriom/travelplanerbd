from django.urls import path
from travello import views

app_name='travello'

urlpatterns=[
    path('',views.index),
    path('add-itinerary/', views.add_itinerary, name='add_itinerary'),
    path('about/', views.about, name='about'),
    path('add-favorite/<int:dest_id>/', views.add_favorite, name='add_favorite')
]