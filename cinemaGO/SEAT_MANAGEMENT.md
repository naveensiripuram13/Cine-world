# Seat Management Guide

## Adding Balcony Seats (A1-A10)

### Method 1: Using Management Command
```bash
python manage.py create_balcony_seats <screen_id> [--seat-type "Balcony"] [--price 500.0]
```

Example:
```bash
python manage.py create_balcony_seats 1 --seat-type "Balcony" --price 500.0
```

### Method 2: Using Admin Interface
1. Go to Django Admin → Theatres → Screens
2. Click on a screen to edit it
3. Click the "Add Balcony Seats" button (for staff users)
4. This will create 10 seats: A1, A2, A3, ..., A10

### Method 3: From Seat Map (Staff Only)
1. Go to any movie's seat selection page
2. Look for the "Add Balcony Seats" button (only visible to staff)
3. Click and confirm to add 10 balcony seats

## Password Management

### Simple Password Change (Recommended)
1. Login to your account
2. Go to Profile page
3. Click "Change Password"
4. Enter current password and new password
5. No email required!

### Email-based Password Reset (Alternative)
- Use the "Forgot password?" link on login page
- Requires email configuration in settings

## Features Added

### Seat Management
- ✅ Bulk creation of balcony seats (A1-A10)
- ✅ Admin interface integration
- ✅ Staff-only seat creation from frontend
- ✅ Management command for automation

### Password Management
- ✅ Simple password change form
- ✅ No email dependency
- ✅ Current password verification
- ✅ Password confirmation validation
- ✅ Updated profile page with settings

## Usage Examples

### Creating Seats for Screen ID 1
```bash
cd cinemaGO
python manage.py create_balcony_seats 1
```

### Creating Premium Balcony Seats
```bash
python manage.py create_balcony_seats 1 --seat-type "Premium Balcony" --price 750.0
```


