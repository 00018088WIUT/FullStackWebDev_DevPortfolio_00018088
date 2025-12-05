from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Table, Reservation
from .forms import ReservationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail


@login_required(login_url='/accounts/login/')
@login_required(login_url='/accounts/login/')
def book_table(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            
            compatible_tables = Table.objects.filter(capacity__gte=reservation.guests)
            
            available_table = None
            for table in compatible_tables:
                collision = Reservation.objects.filter(
                    table=table,
                    reservation_date=reservation.reservation_date,
                    reservation_time=reservation.reservation_time,
                    status='confirmed'
                ).exists()
                
                if not collision:
                    available_table = table
                    break 
            
            if available_table:
                reservation.table = available_table
                reservation.status = 'confirmed'
                reservation.save()

                if request.user.email:
                    try:
                        send_mail(
                            'Booking Confirmation - Marjon Milliy Taomlar', 
                            f'Hello {request.user.username},\n\nYour table for {reservation.guests} people is confirmed for {reservation.reservation_date} at {reservation.reservation_time}.\n\nThank you for choosing us.\n\nSincerely Marjon Milliy Taomlar.', 
                            'noreply@marjonplov.uz', 
                            [request.user.email], 
                            fail_silently=False,
                        )
                    except Exception as e:
                        print(f"Email failed to send: {e}") 

                messages.success(request, f"Success! Table booked for {reservation.reservation_date}. Confirmation email sent!")
                return redirect('home')
            else:
                messages.error(request, "Sorry, no tables available for that time.")
    else:
        form = ReservationForm()

    return render(request, 'reservations/book_table.html', {'form': form})


@login_required(login_url='/accounts/login/')
def user_bookings(request):
    bookings = Reservation.objects.filter(user=request.user).order_by('-reservation_date')
    return render(request, 'reservations/user_dashboard.html', {'bookings': bookings})

@login_required(login_url='/accounts/login/')
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Reservation, id=booking_id, user=request.user)
    
    if booking.status == 'confirmed':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, "Reservation cancelled successfully.")
    else:
        messages.error(request, "Cannot cancel this reservation.")
    
    return redirect('user_bookings')