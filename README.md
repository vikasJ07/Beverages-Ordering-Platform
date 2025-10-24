# ☕ Beverages Ordering Platform (2024)

An end-to-end ecommerce web application built for ordering hot beverages online. This platform features a responsive user interface, real-time payment integration, and a powerful admin dashboard to manage products, users, and orders.

---

## 🧾 Features

### 🛍️ User Side
- **Browse Products**: View a variety of hot beverages with prices and images.
- **Dynamic Cart**: Add/remove items from cart with instant updates.
- **Order Placement**: Checkout with quantity, delivery details, and secure payment.
- **Secure Payment**: Integrated with Razorpay for real-time and secure online payments.
- **Responsive UI**: Built for seamless use across desktop and mobile devices.

### 🔐 Admin Dashboard
- **Product Management**: Add, edit, and delete beverage listings.
- **Order Management**: View orders, update statuses (e.g., pending, delivered).
- **User Management**: Monitor registered users and their activity.
- **Inventory Control**: Track stock levels and update availability.

---

## 🧪 Technologies Used

| Frontend  | Backend     | Database | Payment |
|-----------|-------------|----------|---------|
| HTML5     | Python      | SQLite   | Razorpay API |
| CSS3      | Django      | SQL ORM  |         |
| JavaScript| Django Admin|          |         |

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/beverages-platform.git
   cd beverages-platform
2. **Create a virtual environment**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
3. **Install dependencies**

    ```bash
    pip install -r requirements.txt
4. **Set up environment variables**
    Create a .env file in the root directory and add:
        ```bash
        RAZORPAY_KEY_ID=your_key_id
        RAZORPAY_KEY_SECRET=your_key_secret
        SECRET_KEY=your_django_secret_key
        DEBUG=True
5. **Apply migrations**
    ```bash
    python manage.py migrate

6. **Run the server**
    ```bash
    python manage.py runserver

## 🌐 Access the App
User Site: http://127.0.0.1:8000/

Admin Panel: http://127.0.0.1:8000/admin/

## 💳 Razorpay Integration
Razorpay is used to handle payment processing securely.

All transactions are managed through Razorpay’s secure gateway.

On successful payment, order records are updated automatically.

To generate your Razorpay keys:

Visit https://dashboard.razorpay.com

Navigate to Settings > API Keys

## 📁 Project Structure

    
    beverages-platform/
    ├── beverages/              # Core app for products & cart
    ├── orders/                 # Order and payment logic
    ├── users/                  # Authentication and user profiles
    ├── static/                 # Static files (CSS, JS)
    ├── templates/              # HTML templates
    ├── media/                  # Uploaded images
    ├── manage.py
    └── requirements.txt 
    
## 👩‍💻 Author
Manju Shree Yadav D

Computer Science Undergraduate @ RV College of Engineering

