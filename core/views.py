from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Show, Booking, City
import uuid

def home(request):
    city_filter = request.GET.get('city')
    
    if city_filter:
        # Complex query: Get movies that have shows in the selected city
        shows = Show.objects.filter(screen__theatre__city__name=city_filter)
        movies = list({show.movie for show in shows}) # Use set to remove duplicates
    else:
        movies = Movie.objects.all()

    cities = City.objects.all()
    return render(request, 'home.html', {'movies': movies, 'cities': cities, 'selected_city': city_filter})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    # Get all shows for this movie, ordered by time
    shows = Show.objects.filter(movie=movie).order_by('time')
    return render(request, 'movie_detail.html', {'movie': movie, 'shows': shows})

def seat_select(request, show_id):
    show = get_object_or_404(Show, pk=show_id)

    if request.method == "POST":
        print("--- FORM SUBMITTED ---") # Debug Print 1
        selected_seats = request.POST.get('seats') 
        user_name = request.POST.get('name')
        
        print(f"User: {user_name}")     # Debug Print 2
        print(f"Seats: {selected_seats}") # Debug Print 3

        if selected_seats:
            seats_list = selected_seats.split(',')
            cost = len(seats_list) * show.price
            
            booking = Booking.objects.create(
                booking_id=str(uuid.uuid4())[:8].upper(),
                show=show,
                user_name=user_name,
                seats=selected_seats,
                total_cost=cost
            )
            print("--- BOOKING CREATED! REDIRECTING... ---") # Debug Print 4
            return redirect('ticket', booking_id=booking.id)
        else:
            print("--- ERROR: NO SEATS SELECTED ---") # Debug Print 5

    # Calculate taken seats
    existing_bookings = Booking.objects.filter(show=show)
    taken_seats = []
    for b in existing_bookings:
        taken_seats.extend(b.seats.split(','))
    
    rows = "ABCDEFGH"
    cols = range(1, 11)
    
    return render(request, 'seat_select.html', {
        'show': show, 
        'rows': rows, 
        'cols': cols, 
        'taken_seats': taken_seats
    })

def ticket(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    return render(request, 'ticket.html', {'booking': booking})