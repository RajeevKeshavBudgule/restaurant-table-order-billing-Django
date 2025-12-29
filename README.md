# Restaurant Table Order & Billing System

This is a Django-based Restaurant Table Order & Billing System.

# Features
- Table management with status
- Menu management (category, price availability)
- Order creation with multiple items
- Automatic table occupy on order creation
- Billing with tax calculation
- PDF bill generation
- Django Admin for management

# Tech Stack
- Python
- Django
- Django REST Framework
- SQLite
- ReportLab

# Project Structure
- tables/      : Table management
- menu/        : Menu items
- orders/      : Orders and order items
- billing/     : Billing and PDF generation
- templates/   : HTML templates
- config/      : Project settings and URLs

# Application Flow
1. Create tables and menu items
2. Place order for a table
3. Table becomes OCCUPIED automatically
4. Generate bill
5. Pay bill
6. Table becomes AVAILABLE again
7. Generate PDF bill

# Run Project
python -m venv env  
env\Scripts\activate  
pip install django djangorestframework reportlab  
python manage.py migrate  
python manage.py createsuperuser  
python manage.py runserver  

# URLs
Admin: http://127.0.0.1:8000/admin/  
PDF Bill: /bill/pdf/<bill_id>/

# Author
Rajeev Budgule
rajbudgule143@gmail.com
