# 🛒 NovaMarket - Modern Django E-commerce Platform

![NovaMarket Banner](https://via.placeholder.com/1200x400)

## 📌 Overview

**NovaMarket** is a modern full-stack e-commerce web application built with **Django**.

The project was developed to explore real-world e-commerce workflows, including:

* Product management
* User authentication
* Shopping cart operations
* Order processing
* Customer reviews
* Cloud-based media storage

After learning Django fundamentals during my internship at **CodeAlpha**, I challenged myself to build a complete e-commerce platform from scratch in order to apply my knowledge of:

* Backend development
* Database modeling
* Django architecture
* Responsive frontend design
* Application deployment

NovaMarket aims to provide customers with a smooth, intuitive, and responsive shopping experience.

---

# 📑 Table of Contents

* [Features](#-features)
* [Technologies Used](#-technologies-used)
* [Project Architecture](#-project-architecture)
* [Installation and Setup](#-installation-and-setup)
* [Deployment](#-deployment)
* [Learning Objectives](#-learning-objectives)
* [Future Improvements](#-future-improvements)
* [Screenshots](#-screenshots)
* [Author](#-author)

---

# ✨ Features

## 👤 User Management

* User registration and authentication
* Login and logout functionality
* User profile management

---

## 🛍️ Product Management

* Product catalog
* Product categories
* Product detail pages
* Product search functionality
* Product ratings and customer reviews

---

## 🛒 Shopping Experience

* Add products to cart
* Update cart quantities
* Remove products from cart
* Checkout process
* Cash on Delivery workflow
* Order history tracking

---

## ☁️ Media Management

* Cloud-based image storage using **Cloudinary**
* Optimized product images
* Efficient media handling

---

## 📱 Responsive Design

* Mobile-friendly interface
* Modern and clean user interface
* Responsive layouts using **Tailwind CSS**

---

# 🛠️ Technologies Used

## Backend

* Python
* Django

## Frontend

* HTML5
* JavaScript
* Tailwind CSS
* HTMX

## Database

* SQLite (Development)

## Cloud Services

* Cloudinary (Media storage)

## Deployment & Tools

* Git
* GitHub
* Render

---

# 🏗️ Project Architecture

NovaMarket follows Django's application-based architecture:

```
NovaMarket
│
├── cart
│   └── Shopping cart management
│
├── core
│   └── Main website functionality
│
├── order
│   └── Order processing
│
├── product
│   └── Products, categories and reviews
│
├── novaMarket
│   └── Project configuration
│
├── static
│   └── CSS, JavaScript and static assets
│
├── templates
│   └── HTML templates
│
└── manage.py
```

---

# ⚙️ Installation and Setup

## 1. Clone the repository

```bash
git clone https://github.com/your-username/NovaMarket-Django-Ecommerce.git

cd NovaMarket-Django-Ecommerce
```

---

## 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key

DEBUG=True

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```

---

## 5. Apply database migrations

```bash
python manage.py migrate
```

---

## 6. Create an administrator account

```bash
python manage.py createsuperuser
```

---

## 7. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```
http://127.0.0.1:8000/
```

---

# 🚀 Deployment

NovaMarket is prepared for deployment using **Render**.

The application includes:

* Environment variables for sensitive information
* Cloudinary integration for media files
* Production-ready configuration

---

# 🎯 Learning Objectives

Through this project, I improved my understanding of:

* Django project architecture
* Django ORM and database modeling
* Authentication systems
* User-generated content management
* Media storage solutions
* Responsive frontend development
* Preparing Django applications for deployment

---

# 🔮 Future Improvements

Possible future enhancements:

* Online payment integration
* Wishlist functionality
* Advanced product filtering
* Email notifications
* Customer dashboard improvements
* Product recommendation system

---

# 📸 Screenshots

*Add screenshots of the application interface here.*

Examples:

* Homepage
* Product details page
* Shopping cart
* Checkout page
* User profile

---

# 👩‍💻 Author

**Manel Kammoun**

* GitHub:[ Add your GitHub profile link](https://github.com/ManelKammoun-05)
* LinkedIn: www.linkedin.com/in/manel-kammoun

---

⭐ If you like this project, feel free to give it a star!
