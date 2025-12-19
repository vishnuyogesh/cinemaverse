from django.contrib import admin
from .models import City, Movie, Theatre, Screen, Show, Booking

admin.site.register(City)
admin.site.register(Movie)
admin.site.register(Theatre)
admin.site.register(Screen)
admin.site.register(Show)
admin.site.register(Booking)