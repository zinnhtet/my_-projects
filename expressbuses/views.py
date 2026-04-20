from django.shortcuts import render

from django.http import JsonResponse

from .models import City, Bus, Route, Seat, Passenger, Booking

# Create your views here.


def home(request):
    return render(request, "expressbuses/home.html", {
        "cities": City.objects.all(),
        "buses": Bus.objects.all(),
        "routes": Route.objects.all(),
        "seats": Seat.objects.all(),
        "passengers": Passenger.objects.all(),
        "bookings": Booking.objects.all(),
    })

def search_cities(request):
    query = request.GET.get("q", "")

    cities = City.objects.filter(
        name__icontains=query
    ).values_list("name", flat=True)

    return JsonResponse(list(cities), safe=False)

def select_buses(request):
    origin_name = request.GET.get("origin")
    destination_name = request.GET.get("destination")
    travel_date = request.GET.get("booking_date")

    origin = City.objects.filter(name=origin_name).first()
    destination = City.objects.filter(name=destination_name).first()

    if not origin or not destination:
        return render(request, "expressbuses/select_buses.html", {
            "buses": [],
            "origin": origin_name,
            "destination": destination_name,
            "error": "Invalid cities"
        })

    # Get routes sorted by departure time
    routes = Route.objects.filter(
        origin=origin, 
        destination=destination
    ).order_by('departure_time')

    buses = routes

    return render(request, "expressbuses/select_buses.html", {
        "buses": buses,
        "origin": origin,
        "destination": destination,
        "travel_date": travel_date
    })

def select_seats(request):
    route_id = request.GET.get("route_id")
    travel_date = request.GET.get("travel_date")
    route = Route.objects.filter(pk=route_id).first()

    if not route:
        return render(request, "expressbuses/select_seats.html", {
            "error": "Please select a valid bus route.",
        })

    seats = Seat.objects.filter(route=route).order_by("seat_number")
    if not seats.exists():
        seats_to_create = []
        for i in range(route.bus.total_seat):
            row = chr(ord('A') + (i // 4))
            number = (i % 4) + 1
            seat_number = f"{row}{number}"
            seats_to_create.append(Seat(bus=route.bus, route=route, seat_number=seat_number))
        Seat.objects.bulk_create(seats_to_create)
        seats = Seat.objects.filter(route=route).order_by("seat_number")

    # Group seats by row for bus layout
    seats_by_row = {}
    for seat in seats:
        row = seat.seat_number[0]
        if row not in seats_by_row:
            seats_by_row[row] = []
        seats_by_row[row].append(seat)

    # Separate left and right seats (not needed for row layout)
    # left_seats = [seat for seat in seats if seat.seat_number[-1] in '12']
    # right_seats = [seat for seat in seats if seat.seat_number[-1] in '34']

    selected_seat = None
    seat_error = None
    if request.method == "POST":
        seat_id = request.POST.get("seat_id")
        selected_seat = Seat.objects.filter(pk=seat_id, route=route).first()
        if not selected_seat:
            seat_error = "Please select a valid seat."
        elif selected_seat.is_booked:
            seat_error = f"Seat {selected_seat.seat_number} is already booked."

    return render(request, "expressbuses/select_seats.html", {
        "route": route,
        "seats_by_row": seats_by_row,
        "origin": route.origin,
        "destination": route.destination,
        "travel_date": travel_date,
        "selected_seat": selected_seat,
        "seat_error": seat_error,
    })
