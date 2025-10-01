from django.core.management.base import BaseCommand
from students.models import Block, Room, Seat, Student, Allocation
from django.utils import timezone
import random

class Command(BaseCommand):
    help = 'Create demo data for hall management system'

    def handle(self, *args, **options):
        # Create Blocks
        blocks_data = [
            {'block_name': 'Block A'},
            {'block_name': 'Block B'},
        ]
        
        for block_data in blocks_data:
            block, created = Block.objects.get_or_create(
                block_name=block_data['block_name'],
                defaults=block_data
            )
            if created:
                self.stdout.write(f'Created block: {block.block_name}')

        # Create Rooms (3 per block)
        for block in Block.objects.all():
            for room_num in range(1, 4):
                room, created = Room.objects.get_or_create(
                    block=block,
                    room_number=f"{room_num:02d}",
                    defaults={
                        'total_seats': 10,
                    }
                )
                if created:
                    self.stdout.write(f'Created room: {room}')

        # Create Seats (10 per room)
        for room in Room.objects.all():
            for seat_num in range(1, 11):
                seat, created = Seat.objects.get_or_create(
                    room=room,
                    seat_number=f"{seat_num:02d}",
                    defaults={
                        'status': 'vacant'
                    }
                )
                if created:
                    self.stdout.write(f'Created seat: {seat}')

        # Create Students
        students_data = [
            {'name': 'Ahmed Hassan', 'roll': '2021001', 'department': 'CSE', 'semester': '7', 'phone': '01711111111', 'guardian_name': 'Abdul Hassan'},
            {'name': 'Fatima Rahman', 'roll': '2021002', 'department': 'CSE', 'semester': '7', 'phone': '01722222222', 'guardian_name': 'Rahman Ali'},
            {'name': 'Mohammad Ali', 'roll': '2021003', 'department': 'EEE', 'semester': '6', 'phone': '01733333333', 'guardian_name': 'Ali Ahmed'},
            {'name': 'Ayesha Khan', 'roll': '2021004', 'department': 'EEE', 'semester': '6', 'phone': '01744444444', 'guardian_name': 'Khan Saheb'},
            {'name': 'Omar Farooq', 'roll': '2021005', 'department': 'ME', 'semester': '5', 'phone': '01755555555', 'guardian_name': 'Farooq Ahmed'},
        ]
        
        for student_data in students_data:
            student, created = Student.objects.get_or_create(
                roll=student_data['roll'],
                defaults=student_data
            )
            if created:
                self.stdout.write(f'Created student: {student.name}')

        # Allocate seats to students
        students = Student.objects.all()
        vacant_seats = list(Seat.objects.filter(status='vacant'))
        
        for student in students:
            if vacant_seats:
                seat = random.choice(vacant_seats)
                vacant_seats.remove(seat)
                
                allocation, created = Allocation.objects.get_or_create(
                    student=student,
                    seat=seat,
                    defaults={}
                )
                
                if created:
                    seat.status = 'occupied'
                    seat.save()
                    self.stdout.write(f'Allocated {seat} to {student.name}')

        self.stdout.write(self.style.SUCCESS('Demo data created successfully!'))