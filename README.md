<div align="center">

# ⛩️ Japan Web Platform — Backend API & Services

**Enterprise RESTful API with Multi-language Support, Swagger Docs, and Telegram Bot Integration**

[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/Django_REST_Framework-3.16-red?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![Aiogram](https://img.shields.io/badge/Aiogram-3.4-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/aiogram/aiogram)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Swagger](https://img.shields.io/badge/Swagger-OpenAPI_3.0-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)](https://swagger.io/)

</div>

---

## 📌 Project Overview

**Japan Web Backend** is a modular, high-availability web service engineered to power educational and cultural exchange platforms related to Japan. It integrates an asynchronous Telegram bot for immediate client notifications, provides multilingual content delivery (Japanese, English, Uzbek/Russian), and features complete OpenAPI/Swagger interactive documentation.

---

## 🚀 Key Highlights

- **🌐 Internationalization (i18n)**: Integrated `django-modeltranslation` for seamless multi-language database content support.
- **📑 Auto-Generated API Documentation**: Interactive Swagger (`drf-yasg`) and ReDoc interfaces for effortless frontend integration.
- **🤖 Integrated Telegram Notification Bot**: Built with modern **Aiogram 3**, listening for user inquiries and contact requests in real time.
- **🎨 Modern Admin Interface**: Styled with `django-jazzmin` providing an intuitive and responsive management dashboard.
- **📦 Scalable Architecture**: Separated applications (`core`, `products`, `services`, `contact`, `faq`, `bot`) following clean domain-driven patterns.
- **🐳 Container Ready**: Fully Dockerized with `docker-compose`, production-ready Gunicorn WSGI server, and Whitenoise static collection.

---

## 🛠 Tech Stack

| Component | Technology |
| :--- | :--- |
| **Framework** | Django 5.2 & Django REST Framework (DRF) 3.16 |
| **Telegram Bot** | Aiogram 3.4.1 (Asynchronous bot engine) |
| **Database** | MySQL / PostgreSQL with connection pooling |
| **Admin UI** | Django Jazzmin |
| **API Docs** | drf-yasg (OpenAPI / Swagger UI) |
| **Multilingual** | `django-modeltranslation` & Django Locale |
| **Deployment** | Docker, Docker Compose, Gunicorn, Whitenoise |

---

## 📁 Repository Structure

```
Japan-Site-Backend/
├── bot/                 # Aiogram 3 Telegram bot handlers & dispatcher
├── contact/             # Contact requests, lead capture & inquiries
├── core/                # Project settings, WSGI/ASGI, URL routing
├── faq/                 # Frequently Asked Questions management
├── products/            # Product/service catalog and detailed listings
├── services/            # Business services and consultancy modules
├── shared/              # Common utilities, base models & helpers
├── templates/           # Email & web templates
├── docker-compose.yml   # Multi-service container orchestration
├── dockerfiles/         # Production Dockerfile & entrypoint
├── envs/                # Environment template (.env.example)
├── manage.py            # Django CLI management script
└── requirements.txt     # Python dependencies
```

---

## ⚙️ Installation & Setup

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/SUNNATILLACODER/Japan-Site-Backend.git
cd Japan-Site-Backend

# Setup environment variables
cp envs/.env.example envs/.env   # then fill in real values

# Build and start services
docker-compose up -d --build
```

### Option 2: Local Setup

```bash
# Create virtual environment
python -m venv venv
# Activate on Windows:
venv\Scripts\activate
# Activate on Linux/Mac:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Configure environment (MySQL credentials, SECRET_KEY, BOT_TOKEN)
cp envs/.env.example envs/.env

# Apply migrations
python manage.py migrate

# Create administrator account
python manage.py createsuperuser

# Run server
python manage.py runserver
```

---

## 🔑 Environment Variables

All settings are read from `envs/.env` (see [`envs/.env.example`](envs/.env.example)).

| Variable | Purpose |
| :--- | :--- |
| `SECRET_KEY`, `DEBUG` | Django core settings |
| `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS` | Allowed hosts and cross-origin access |
| `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` | Initial admin account |
| `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, `MYSQL_PORT` | MySQL connection |
| `BOT_TOKEN`, `ADMINS`, `CHANNELS` | Telegram notification bot |

---

## 📖 API Documentation Endpoints

Once the application is running:
- **Swagger UI**: `http://localhost:8000/swagger/`
- **ReDoc**: `http://localhost:8000/redoc/`
- **Jazzmin Admin Panel**: `http://localhost:8000/admin/`

---

## 👨‍💻 Author

**Sunnatilla Sharipov**
- GitHub: [@SUNNATILLACODER](https://github.com/SUNNATILLACODER)
- Telegram: [@war1pov_developer](https://t.me/war1pov_developer)
- Portfolio: [sunnatillasharipov.uz](https://sunnatillasharipov.uz)
- Email: sunnatillasharipov6@gmail.com
