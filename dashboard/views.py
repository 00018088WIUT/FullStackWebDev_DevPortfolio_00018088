from django.shortcuts import render, redirect, get_object_or_404
from reservations.models import Reservation
from django.contrib.auth.decorators import login_required

@login_required(login_url='/accounts/login/')
def admin_dashboard(request):
    if request.user.is_staff == False:
        return redirect('home')

    all_bookings = Reservation.objects.all().order_by('-reservation_date')
    
    total_count = 0
    pending_count = 0
    confirmed_count = 0
    cancelled_count = 0
    
    for booking in all_bookings:
        total_count = total_count + 1
        
        if booking.status == 'pending':
            pending_count = pending_count + 1
        elif booking.status == 'confirmed':
            confirmed_count = confirmed_count + 1
        elif booking.status == 'cancelled':
            cancelled_count = cancelled_count + 1

    context = {
        'bookings': all_bookings,
        'total': total_count,
        'pending': pending_count,
        'confirmed': confirmed_count,
        'cancelled': cancelled_count
    }
    
    return render(request, 'dashboard/admin_panel.html', context)

@login_required
def update_status(request, booking_id, new_status):
    if request.user.is_staff == False:
        return redirect('home')
        
    booking = get_object_or_404(Reservation, id=booking_id)
    
    booking.status = new_status
    booking.save()
    
    return redirect('admin_dashboard')