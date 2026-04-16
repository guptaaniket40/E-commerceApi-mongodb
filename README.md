# 🛒 E-Commerce API

A RESTful API built with Django REST Framework and MongoDB (MongoEngine) for managing products, carts, and orders.

---

## 📌 Features

- Product Management (CRUD)
- Cart System
- Add to Cart
- Remove from Cart
- Checkout System
- MongoDB Integration

---

## 🧰 Tech Stack

- Python
- Django
- Django REST Framework
- MongoDB
- MongoEngine

---

## ⚙️ Setup Instructions

### 1. Clone Repository
git clone https://github.com/your-username/ecommerce-api.git  
cd ecommerce-api  

### 2. Create Virtual Environment
python -m venv myvenv  
myvenv\Scripts\activate  

### 3. Install Dependencies
pip install -r requirements.txt  

---

## 🔑 Environment Variables

Create a `.env` file:

MONGO_DB_NAME=ecommerce  
MONGO_HOST=localhost  
MONGO_PORT=27017  

---

## ▶️ Run Project

python manage.py runserver  

Server will run on:  
http://127.0.0.1:8000/

---

## 📡 API Endpoints

### Products
GET /api/products/  
POST /api/products/  
GET /api/products/<id>/  
PUT /api/products/<id>/  
DELETE /api/products/<id>/  

### Cart
POST /api/create-cart/  
POST /api/add-to-cart/  
GET /api/cart/<cart_id>/  
DELETE /api/cart/remove/<item_id>/?cart_id=<cart_id>  

### Checkout
POST /api/checkout/  

---

## 🧪 Sample Request

{
  "name": "Jeans",
  "description": "Blue denim jeans",
  "price": 1299
}

---

## 📂 Project Structure

ecommerce-api/  
│── myapp/  
│── myproject/  
│── manage.py  
│── requirements.txt  
│── .env  

---

## ⚠️ Notes

- Make sure MongoDB is running:
  mongod  

- No SQL database required  
- Authentication disabled  

---

## 👨‍💻 Author

Aniket Gupta
