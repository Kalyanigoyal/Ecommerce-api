E-commerce API with Caching and Real-time Notifications
A comprehensive Django REST API for an e-commerce system featuring JWT authentication, Redis caching, real-time WebSocket notifications, and robust order management.
Features

User Authentication: JWT-based registration, login, and profile management.
Product Management: Manage categories and products with admin controls.
Shopping Cart: Add, update, and remove items from the cart.
Order System: Full order workflow with status tracking.
Caching: Redis-based caching for improved performance.
Real-time Notifications: WebSocket-based order status updates.
API Documentation: Interactive Swagger UI for API exploration.

Technology Stack

Django 4.2.7
Django REST Framework
PostgreSQL
Redis
Django Channels (WebSockets)
JWT Authentication

Installation
Prerequisites

Python 3.8+
PostgreSQL
Redis
Docker (optional)

Setup Instructions

Clone the Repository
git clone <your-repo-url>
cd ecommerce_api


Create Virtual Environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


Install Dependencies
pip install -r requirements.txt


Environment Setup
cp .env.example .env

Edit .env with your PostgreSQL and Redis configurations.

Database and Redis Setup

Using Docker:docker-compose up -d db redis


Local Installation: Install PostgreSQL and Redis locally and ensure they are running.


Django Setup
python manage.py makemigrations authentication products orders
python manage.py migrate
python manage.py createsuperuser


Run the Server

Development Server:python manage.py runserver


With WebSocket Support (using Daphne):daphne -p 8000 ecommerce_api.asgi:application





API Endpoints
Authentication

POST /api/auth/register/ - Register a new user
POST /api/auth/login/ - User login
POST /api/auth/token/refresh/ - Refresh JWT token
GET/PUT /api/auth/profile/ - Manage user profile

Products

GET /api/products/ - List products (supports filtering and pagination)
POST /api/products/ - Create product (admin only)
GET /api/products/{id}/ - Get product details
PUT/PATCH /api/products/{id}/ - Update product (admin only)
DELETE /api/products/{id}/ - Delete product (admin only)

Categories

GET /api/products/categories/ - List categories
POST /api/products/categories/ - Create category (admin only)
GET /api/products/categories/{id}/ - Get category details
PUT/PATCH /api/products/categories/{id}/ - Update category (admin only)
DELETE /api/products/categories/{id}/ - Delete category (admin only)

Orders

GET /api/orders/cart/ - Get user's cart
POST /api/orders/cart/add/ - Add item to cart
PUT/DELETE /api/orders/cart/items/{id}/ - Update/remove cart item
POST /api/orders/create/ - Create order from cart
GET /api/orders/ - List user's orders
GET /api/orders/{id}/ - Get order details
PATCH /api/orders/{id}/status/ - Update order status (admin only)

Filtering and Pagination
Product Filtering
Filter products using query parameters:

category: Filter by category ID
min_price: Minimum price
max_price: Maximum price
in_stock: Stock availability (true/false)

Example: /api/products/?category=1&min_price=10&max_price=100&in_stock=true
Pagination
All list endpoints support pagination with a default of 10 items per page.
WebSocket Notifications
Connect to /ws/notifications/ for real-time order status updates.
Example JavaScript:
const token = 'your-jwt-token';
const socket = new WebSocket(`ws://localhost:8000/ws/notifications/?token=${token}`);

socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    console.log('Notification:', data.message);
};

Caching
Redis caching is implemented for:

Product listings (1-hour timeout)
Category listings (1-hour timeout)
Individual product details (1-hour timeout)

Cache is automatically invalidated on product or category updates.
Testing
Run tests:
python manage.py test

With coverage:
pip install coverage
coverage run manage.py test
coverage report

API Documentation
Access interactive Swagger documentation at /api/docs/ when the server is running.
Deployment
For production:

Set DEBUG=False in .env.
Configure proper database and Redis URLs.
Set up static file serving.
Use a production WSGI/ASGI server (e.g., Gunicorn with Uvicorn).
Configure CORS settings.

Useful Development Commands
# Make migrations when models change
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start Django shell
python manage.py shell

# Check for issues
python manage.py check

# Run tests
python manage.py test

# Collect static files (for production)
python manage.py collectstatic

Contributing

Fork the repository.
Create a feature branch.
Make changes and add tests.
Submit a pull request.
