from django.db import models
from django.utils import timezone


class Block(models.Model):
    block_name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.block_name
    
    class Meta:
        ordering = ['block_name']


class Room(models.Model):
    block = models.ForeignKey(Block, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=20)
    total_seats = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.block.block_name} - Room {self.room_number}"
    
    def get_occupied_seats_count(self):
        return self.seats.filter(status='occupied').count()
    
    def get_vacant_seats_count(self):
        return self.seats.filter(status='vacant').count()
    
    class Meta:
        unique_together = ['block', 'room_number']
        ordering = ['block__block_name', 'room_number']


class Student(models.Model):
    DEPARTMENT_CHOICES = [
        ('CSE', 'Computer Science & Engineering'),
        ('EEE', 'Electrical & Electronic Engineering'),
        ('CE', 'Civil Engineering'),
        ('ME', 'Mechanical Engineering'),
        ('BBA', 'Bachelor of Business Administration'),
        ('MBA', 'Master of Business Administration'),
        ('ENG', 'English'),
        ('MATH', 'Mathematics'),
    ]
    
    SEMESTER_CHOICES = [
        ('1st', '1st Semester'),
        ('2nd', '2nd Semester'),
        ('3rd', '3rd Semester'),
        ('4th', '4th Semester'),
        ('5th', '5th Semester'),
        ('6th', '6th Semester'),
        ('7th', '7th Semester'),
        ('8th', '8th Semester'),
    ]
    
    name = models.CharField(max_length=100)
    roll = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
    semester = models.CharField(max_length=10, choices=SEMESTER_CHOICES)
    phone = models.CharField(max_length=15)
    guardian_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} (Roll: {self.roll})"
    
    def get_current_allocation(self):
        return self.allocations.filter(release_date__isnull=True).first()
    
    class Meta:
        ordering = ['name']


class Seat(models.Model):
    STATUS_CHOICES = [
        ('vacant', 'Vacant'),
        ('occupied', 'Occupied'),
    ]
    
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='vacant')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.room} - Seat {self.seat_number} ({self.status})"
    
    def get_current_student(self):
        allocation = self.allocations.filter(release_date__isnull=True).first()
        return allocation.student if allocation else None
    
    class Meta:
        unique_together = ['room', 'seat_number']
        ordering = ['room__block__block_name', 'room__room_number', 'seat_number']


class Allocation(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='allocations')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name='allocations')
    allocation_date = models.DateTimeField(default=timezone.now)
    release_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        status = "Active" if self.release_date is None else "Released"
        return f"{self.student.name} - {self.seat} ({status})"
    
    def is_active(self):
        return self.release_date is None
    
    def release_seat(self):
        self.release_date = timezone.now()
        self.seat.status = 'vacant'
        self.seat.save()
        self.save()
    
    class Meta:
        ordering = ['-allocation_date']
