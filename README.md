# ChainMap API

A modular Django REST Framework backend for managing Vendors, Products, Courses, Certifications and their mappings.

## Tech Stack
- Django
- Django REST Framework (APIView only)
- drf-yasg (Swagger + ReDoc)

## Setup Steps

### 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run migrations
python manage.py makemigrations
python manage.py migrate

### 4. Create superuser
python manage.py createsuperuser

### 5. Run server
python manage.py runserver

## Installed Apps
- vendor
- product
- course
- certification
- vendor_product_mapping
- product_course_mapping
- course_certification_mapping

## API Endpoints
| Method | URL | Description |
|--------|-----|-------------|
| GET/POST | /api/vendors/ | List & create vendors |
| GET/PUT/PATCH/DELETE | /api/vendors/<id>/ | Retrieve, update, delete vendor |
| GET/POST | /api/products/ | List & create products |
| GET/PUT/PATCH/DELETE | /api/products/<id>/ | Retrieve, update, delete product |
| GET/POST | /api/courses/ | List & create courses |
| GET/PUT/PATCH/DELETE | /api/courses/<id>/ | Retrieve, update, delete course |
| GET/POST | /api/certifications/ | List & create certifications |
| GET/PUT/PATCH/DELETE | /api/certifications/<id>/ | Retrieve, update, delete certification |
| GET/POST | /api/vendor-product-mappings/ | List & create vendor-product mappings |
| GET/POST | /api/product-course-mappings/ | List & create product-course mappings |
| GET/POST | /api/course-certification-mappings/ | List & create course-certification mappings |

## API Documentation
- Swagger UI: http://127.0.0.1:8000/swagger/
- ReDoc: http://127.0.0.1:8000/redoc/

## Filtering
- /api/vendor-product-mappings/?vendor_id=1
- /api/product-course-mappings/?product_id=2
- /api/course-certification-mappings/?course_id=3