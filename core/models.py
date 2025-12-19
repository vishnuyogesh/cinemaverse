from django.db import models
import uuid

class City(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        verbose_name_plural = "Cities"
    
    def __str__(self): return self.name


class Movie(models.Model):
    title = models.CharField(max_length=200)
    
    poster = models.CharField(max_length=100, help_text="Enter filename (e.g. dune.jpg)") 
    genre = models.CharField(max_length=100)
    duration_mins = models.IntegerField(default=120)
    rating = models.FloatField(default=8.0)
    description = models.TextField(blank=True)

    def __str__(self): return self.title

class Theatre(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='theatres')
    name = models.CharField(max_length=200) 
    address = models.TextField(blank=True)
    
    def __str__(self): return f"{self.name} - {self.city.name}"

class Screen(models.Model):
    theatre = models.ForeignKey(Theatre, on_delete=models.CASCADE, related_name='screens')
    name = models.CharField(max_length=50) 
    
    def __str__(self): return f"{self.name} at {self.theatre.name}"

class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE)
    time = models.DateTimeField()
    price = models.IntegerField(default=250)
    
    def __str__(self):
        return f"{self.movie.title} | {self.screen.theatre.name} | {self.time.strftime('%d %b %H:%M')}"

class Booking(models.Model):
    
    booking_id = models.CharField(max_length=10, unique=True, default=uuid.uuid4) 
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    user_name = models.CharField(max_length=100)
    
    seats = models.TextField() 
    total_cost = models.IntegerField()
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"Ticket #{str(self.booking_id)[:8]}"