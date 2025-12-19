from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('book/<int:show_id>/', views.seat_select, name='seat_select'),
    path('ticket/<int:booking_id>/', views.ticket, name='ticket'),
]