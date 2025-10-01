from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.utils import timezone
from .models import Block, Room, Student, Seat, Allocation
from .forms import StudentForm, AllocationForm


def dashboard(request):
    """Dashboard with statistics"""
    total_seats = Seat.objects.count()
    occupied_seats = Seat.objects.filter(status='occupied').count()
    vacant_seats = Seat.objects.filter(status='vacant').count()
    total_students = Student.objects.count()
    total_blocks = Block.objects.count()
    total_rooms = Room.objects.count()
    
    # Recent allocations
    recent_allocations = Allocation.objects.filter(release_date__isnull=True)[:5]
    
    context = {
        'total_seats': total_seats,
        'occupied_seats': occupied_seats,
        'vacant_seats': vacant_seats,
        'total_students': total_students,
        'total_blocks': total_blocks,
        'total_rooms': total_rooms,
        'recent_allocations': recent_allocations,
        'occupancy_percentage': round((occupied_seats / total_seats * 100) if total_seats > 0 else 0, 1),
    }
    return render(request, 'students/dashboard.html', context)


def student_list(request):
    """List all students"""
    search_query = request.GET.get('search', '')
    department_filter = request.GET.get('department', '')
    
    students = Student.objects.all()
    
    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) |
            Q(roll__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    if department_filter:
        students = students.filter(department=department_filter)
    
    departments = Student.DEPARTMENT_CHOICES
    
    context = {
        'students': students,
        'search_query': search_query,
        'department_filter': department_filter,
        'departments': departments,
    }
    return render(request, 'students/student_list.html', context)


@login_required
def student_create(request):
    """Create new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student created successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add New Student'})


@login_required
def student_edit(request, pk):
    """Edit existing student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})


@login_required
def student_delete(request, pk):
    """Delete student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    
    return render(request, 'students/student_confirm_delete.html', {'student': student})


def seat_list(request):
    """List all seats with filters"""
    status_filter = request.GET.get('status', '')
    block_filter = request.GET.get('block', '')
    
    seats = Seat.objects.select_related('room__block').all()
    
    if status_filter:
        seats = seats.filter(status=status_filter)
    
    if block_filter:
        seats = seats.filter(room__block__id=block_filter)
    
    blocks = Block.objects.all()
    status_choices = Seat.STATUS_CHOICES
    
    context = {
        'seats': seats,
        'status_filter': status_filter,
        'block_filter': block_filter,
        'blocks': blocks,
        'status_choices': status_choices,
    }
    return render(request, 'students/seat_list.html', context)


@login_required
def allocate_seat(request):
    """Allocate seat to student"""
    if request.method == 'POST':
        form = AllocationForm(request.POST)
        if form.is_valid():
            student = form.cleaned_data['student']
            seat = form.cleaned_data['seat']
            
            # Check if student already has an active allocation
            if student.get_current_allocation():
                messages.error(request, f'{student.name} already has an allocated seat!')
                return render(request, 'students/allocate_seat.html', {'form': form})
            
            # Check if seat is available
            if seat.status == 'occupied':
                messages.error(request, f'Seat {seat.seat_number} in {seat.room} is already occupied!')
                return render(request, 'students/allocate_seat.html', {'form': form})
            
            # Create allocation
            allocation = Allocation.objects.create(student=student, seat=seat)
            seat.status = 'occupied'
            seat.save()
            
            messages.success(request, f'Seat {seat.seat_number} allocated to {student.name} successfully!')
            return redirect('seat_list')
    else:
        form = AllocationForm()
    
    return render(request, 'students/allocate_seat.html', {'form': form})


@login_required
def release_seat(request, allocation_id):
    """Release allocated seat"""
    allocation = get_object_or_404(Allocation, id=allocation_id, release_date__isnull=True)
    
    if request.method == 'POST':
        allocation.release_seat()
        messages.success(request, f'Seat {allocation.seat.seat_number} released from {allocation.student.name}!')
        return redirect('seat_list')
    
    return render(request, 'students/release_seat.html', {'allocation': allocation})


def allocation_list(request):
    """List all allocations"""
    status_filter = request.GET.get('status', '')
    
    allocations = Allocation.objects.select_related('student', 'seat__room__block').all()
    
    if status_filter == 'active':
        allocations = allocations.filter(release_date__isnull=True)
    elif status_filter == 'released':
        allocations = allocations.filter(release_date__isnull=False)
    
    context = {
        'allocations': allocations,
        'status_filter': status_filter,
    }
    return render(request, 'students/allocation_list.html', context)
