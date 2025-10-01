# Hall Management System

A comprehensive Django-based Hall Management System for educational institutions to manage student accommodation, seat allocation, and room management efficiently.

## 🎯 Features

### Core Functionality
- **Student Management**: Add, edit, view, and delete student records
- **Room & Seat Management**: Organize accommodations by blocks, rooms, and individual seats
- **Seat Allocation**: Allocate and release seats to/from students
- **Dashboard Analytics**: Real-time statistics and occupancy tracking
- **Search & Filter**: Advanced filtering options for students, seats, and allocations

### Key Modules
- **Block Management**: Organize accommodation into logical blocks
- **Room Management**: Manage rooms within blocks with configurable seat capacity
- **Student Records**: Maintain comprehensive student information including department, semester, and contact details
- **Allocation Tracking**: Track seat assignments with allocation and release dates
- **Occupancy Reports**: Monitor seat utilization and availability

## 🚀 Technology Stack

- **Backend**: Django 5.2.6
- **Database**: PostgreSQL
- **Frontend**: HTML, CSS, Bootstrap 5
- **Form Handling**: Crispy Forms, Widget Tweaks
- **Authentication**: Django's built-in authentication system

## 📋 Prerequisites

Before running this project, ensure you have:

- Python 3.8 or higher
- PostgreSQL database
- pip (Python package installer)
- Virtual environment (recommended)

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/arafatkhan/hall-management.git
cd hall-management
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install django psycopg2-binary django-crispy-forms crispy-bootstrap5 django-widget-tweaks
```

### 4. Database Configuration
Update the database settings in `hall_management/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Load Demo Data (Optional)
```bash
python manage.py create_demo_data
```

### 8. Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## 📊 Project Structure

```
hall-management/
├── hall_management/          # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── students/                 # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URL patterns
│   ├── admin.py             # Admin interface
│   ├── templates/           # HTML templates
│   └── management/          # Custom management commands
├── manage.py                # Django management script
└── README.md               # Project documentation
```

## 🗃️ Database Models

### Block
- `block_name`: Unique identifier for accommodation blocks
- `created_at`: Timestamp of creation

### Room
- `block`: Foreign key to Block
- `room_number`: Room identifier within a block
- `total_seats`: Maximum seat capacity
- `created_at`: Timestamp of creation

### Student
- `name`: Full name of the student
- `roll`: Unique roll number
- `department`: Academic department (CSE, EEE, CE, ME, BBA, MBA, ENG, MATH)
- `semester`: Current semester (1st to 8th)
- `phone`: Contact number
- `guardian_name`: Guardian's name
- `created_at`: Registration timestamp

### Seat
- `room`: Foreign key to Room
- `seat_number`: Seat identifier within a room
- `status`: Current status (vacant/occupied)
- `created_at`: Timestamp of creation

### Allocation
- `student`: Foreign key to Student
- `seat`: Foreign key to Seat
- `allocation_date`: When the seat was allocated
- `release_date`: When the seat was released (null for active allocations)
- `created_at`: Record creation timestamp

## 🎨 User Interface

### Dashboard
- Total seats, occupied/vacant seat counts
- Student and accommodation statistics
- Recent allocations overview
- Occupancy percentage display

### Student Management
- Student listing with search and filter options
- Add/Edit student forms
- Department and semester-wise filtering

### Seat Management
- Comprehensive seat listing
- Block and status-based filtering
- Real-time occupancy status

### Allocation Management
- Seat allocation interface
- Release seat functionality
- Allocation history tracking

## 🔧 Available Management Commands

### Create Demo Data
```bash
python manage.py create_demo_data
```
This command creates sample data including:
- Multiple blocks (A, B, C, D)
- Rooms within each block
- Seats for each room
- Sample student records
- Demo allocations

## 🔐 Authentication & Permissions

- Uses Django's built-in authentication system
- Admin panel accessible at `/admin/`
- Login required for create, edit, and delete operations
- Public access for viewing dashboards and lists

## 🌐 URL Patterns

- `/` - Dashboard (homepage)
- `/students/` - Student list
- `/students/add/` - Add new student
- `/students/edit/<id>/` - Edit student
- `/students/delete/<id>/` - Delete student
- `/seats/` - Seat list
- `/allocate/` - Allocate seat
- `/release/<allocation_id>/` - Release seat
- `/allocations/` - Allocation history
- `/admin/` - Django admin panel

## 🔄 Key Features Explained

### Seat Allocation Logic
- Prevents double allocation of students
- Validates seat availability before allocation
- Automatically updates seat status
- Maintains allocation history

### Search & Filter Capabilities
- Student search by name, roll number, or phone
- Seat filtering by status and block
- Department-wise student filtering
- Allocation status filtering

### Data Integrity
- Unique constraints on student roll numbers
- Room-seat number uniqueness within blocks
- Referential integrity with foreign key relationships
- Automatic timestamp tracking

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add some feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Arafat Khan**
- GitHub: [@arafatkhan](https://github.com/arafatkhan)
- Repository: [hall-management](https://github.com/arafatkhan/hall-management)

## 🆘 Support

If you encounter any issues or have questions:

1. Check the existing issues on GitHub
2. Create a new issue with detailed description
3. Include system information and error messages
4. Follow the issue template if available

## 🚀 Future Enhancements

Potential improvements for future versions:
- Payment management integration
- Email notifications for allocations
- Mobile responsive design improvements
- Reporting and analytics dashboard
- Bulk operations for seat management
- Student photo upload functionality
- Advanced search with multiple criteria
- Export data to CSV/PDF formats

---

**Note**: This system is designed for educational institutions managing student accommodations. Ensure proper database backups and security measures in production environments.