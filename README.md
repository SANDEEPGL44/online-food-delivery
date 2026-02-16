# 🍔 Food Delivery Web Application (Django)

A full-featured Food Delivery Web Application built using Django.  
This project allows customers to browse restaurants, order food, track deliveries, and enables restaurant owners and delivery partners to manage operations efficiently.

---

## 📌 Project Overview

This system simulates a real-world food delivery platform similar to Zomato or Swiggy.

It supports multiple user roles:

- 👤 Customer
- 🍽 Restaurant Owner
- 🚚 Delivery Partner
- 🛠 Admin

Each role has its own dashboard and features.

---

## 🚀 Key Features

### 👤 Customer
- User Registration & Login
- Browse Restaurants
- View Menu Items
- Add to Cart
- Checkout System
- Place Orders
- Track Order Status (Placed → Preparing → Out for Delivery → Delivered)
- View Order History

### 🍽 Restaurant Owner
- Restaurant Registration
- Add / Update Menu Items
- View Orders
- Update Order Status
- Revenue Dashboard
- Animated UI Dashboard

### 🚚 Delivery Partner
- Partner Registration
- View Assigned Orders
- Update Delivery Status
- Delivery Dashboard

### 🛠 Admin Panel
- Manage Users
- Manage Restaurants
- Manage Orders
- Assign Delivery Partners
- Full Control via Django Admin

---

## 🛠 Technologies Used

- Python 3
- Django
- HTML5
- CSS3
- Bootstrap
- SQLite3
- Git & GitHub

---

## 📂 Project Structure

foodproject/
│
├── core/
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── templates/
│ └── migrations/
│
├── static/
│ └── css/
│
├── manage.py
└── README.md


---

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/foodproject.git

2️⃣ Navigate to Project Folder
cd foodproject

3️⃣ Create Virtual Environment
python -m venv venv

4️⃣ Activate Virtual Environment

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate

5️⃣ Install Dependencies
pip install -r requirements.txt


If requirements.txt is not available, install Django manually:

pip install django

6️⃣ Run Migrations
python manage.py migrate

7️⃣ Create Superuser (Optional)
python manage.py createsuperuser

8️⃣ Run the Server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/

🧠 Database Models

User (Django Built-in)

Restaurant

MenuItem

Cart

CartItem

Order

OrderItem

DeliveryPartner

🎨 UI Highlights

Creative Animated Dashboards

Gradient Color Themes

Order Status Color Indicators

Responsive Layout

Clean Modern Design

🔐 Security

Django Authentication System

CSRF Protection

Password Hashing

Login Required Decorators

📊 Future Improvements

💳 Online Payment Integration (Razorpay / Stripe)

📍 Live Order Tracking Map

📧 Email Notifications

📱 Improved Mobile Responsiveness

☁ Cloud Deployment (Render / AWS)

🧪 Running Tests
python manage.py test

🌍 Deployment Options

This project can be deployed on:

Render

Railway

PythonAnywhere

AWS EC2

👨‍💻 Author

Sandeep G L
Python Full Stack Developer (Django)