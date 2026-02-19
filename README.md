# Mini ERP Backend (Django + DRF)

## Overview
This is a simple ERP backend system built using Django and Django REST Framework. It supports:
- Product Management
- Customer Management
- Sales Invoice Management
- Automatic Stock Handling
- Sales Reporting API

## Tech Stack
- Python 3.x
- Django 6.x
- Django REST Framework
- SQLite


## Setup Instructions

1. **Clone the repository:**

```bash
git clone https://github.com/ShaliniMS482/Mini_ERP.git
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate   # For Linux/macOS
venv\Scripts\activate     # For Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Apply migrations:**

```bash
python manage.py makemigrations 
python manage.py migrate
```

5. **Run server:**
```bash
python manage.py runserver
```

### API Endpoints

1. **Products**

- GET /api/products/ - List products

- POST /api/products/ - Create product

- GET /api/products/<id>/ - Retrieve product

- PUT /api/products/<id>/ - Update product

2. **Customer**

- GET /api/customers/ - List customers

- POST /api/customers/ - Create customer

3. **Invoice**

- POST /api/invoices/ - Create invoice

4. **Reports**

- GET /api/reports/sales-summary/ - Sales summary report


### API Documentation (Swagger)

The API is fully documented with Swagger. Once the server is running, you can access the interactive documentation:

- **Swagger UI (interactive API docs):**  
  [http://127.0.0.1:8000/swagger/]

- **ReDoc (alternative API docs):**  
  [http://127.0.0.1:8000/redoc/]

These pages display all endpoints, required request bodies, responses, and allow you to test APIs directly from your browser.


#### Business Logic

- Stock is automatically reduced when creating invoices.

- Invoice creation fails if product stock is insufficient.

- Total amount is calculated automatically.

- Transaction atomicity ensures data consistency.

