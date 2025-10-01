from django.contrib import admin
from .models import Block, Room, Student, Seat, Allocation


@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ['block_name', 'created_at']
    search_fields = ['block_name']
    ordering = ['block_name']


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['block', 'room_number', 'total_seats', 'get_occupied_seats_count', 'get_vacant_seats_count']
    list_filter = ['block']
    search_fields = ['room_number', 'block__block_name']
    ordering = ['block__block_name', 'room_number']
    
    def get_occupied_seats_count(self, obj):
        return obj.get_occupied_seats_count()
    get_occupied_seats_count.short_description = 'Occupied Seats'
    
    def get_vacant_seats_count(self, obj):
        return obj.get_vacant_seats_count()
    get_vacant_seats_count.short_description = 'Vacant Seats'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'roll', 'department', 'semester', 'phone', 'guardian_name']
    list_filter = ['department', 'semester']
    search_fields = ['name', 'roll', 'phone']
    ordering = ['name']


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ['room', 'seat_number', 'status', 'get_current_student']
    list_filter = ['status', 'room__block']
    search_fields = ['seat_number', 'room__room_number', 'room__block__block_name']
    ordering = ['room__block__block_name', 'room__room_number', 'seat_number']
    
    def get_current_student(self, obj):
        student = obj.get_current_student()
        return student.name if student else "No Student"
    get_current_student.short_description = 'Current Student'


@admin.register(Allocation)
class AllocationAdmin(admin.ModelAdmin):
    list_display = ['student', 'seat', 'allocation_date', 'release_date', 'is_active']
    list_filter = ['allocation_date', 'release_date', 'seat__room__block']
    search_fields = ['student__name', 'student__roll', 'seat__seat_number']
    ordering = ['-allocation_date']
    
    def is_active(self, obj):
        return obj.is_active()
    is_active.boolean = True
    is_active.short_description = 'Active'
