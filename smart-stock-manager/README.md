# Smart Stock Manager

A full-stack inventory management system with role-based access (Admin, Seller, Stock Manager).

## Project Structure

```
smart-stock-manager/
├── backend/                  # Django REST API
│   ├── manage.py
│   ├── requirements.txt
│   ├── backend/              # Django project package
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── api/                  # Main Django app
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── serializers.py
│       └── views.py
└── front-end/                # Static HTML/CSS/JS frontend
    ├── login.html
    ├── admin_dashboard.html
    ├── seller_dashboard.html
    ├── user_dashboard.html
    ├── styles.css
    ├── script.js
    ├── loginBG1.png
    └── README.md
```

## Setup & Installation

### 1. Prerequisites
- Python 3.10+
- MySQL server running locally

### 2. Create the MySQL database
```sql
CREATE DATABASE smart_stock_db;
```

### 3. Install Python dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure the database
Edit `backend/backend/settings.py` and update the `DATABASES` block:
```python
'PASSWORD': 'your_mysql_password',
```

### 5. Apply migrations & create superuser
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 6. Run the development server
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`.

## API Endpoints

| Method | Endpoint              | Description              | Auth Required |
|--------|-----------------------|--------------------------|---------------|
| POST   | `/api/login/`         | Obtain auth token        | No            |
| GET    | `/api/users/`         | List users               | Yes           |
| GET    | `/api/components/`    | List components/inventory| Yes           |
| GET    | `/api/orders/`        | List orders              | Yes           |
| GET    | `/api/requests/`      | List stock requests      | Yes           |

All viewsets support full CRUD (GET, POST, PUT, PATCH, DELETE).

## Roles

| Role          | Access                                      |
|---------------|---------------------------------------------|
| `admin`       | Full access to all dashboards and data      |
| `seller`      | Seller dashboard, place orders              |
| `stock_manager` | User dashboard, submit stock requests   |
