# 🎓 Academy API – Django REST Framework

A clean and scalable **Online Course Management API** built using **Django REST Framework**.

---

## 🚀 Features
- Instructor management
- Course management
- Student enrollment
- RESTful APIs
- DRF ViewSets & Routers
- Clean project structure

---

## 🛠 Tech Stack
- Python
- Django
- Django REST Framework
- SQLite (default)

---

## 📦 Installation

```bash
git clone https://github.com/your-username/academy-api.git
cd academy-api
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


| Method | Endpoint          | Description       |
| ------ | ----------------- | ----------------- |
| GET    | /api/instructors/ | List instructors  |
| POST   | /api/instructors/ | Create instructor |
| GET    | /api/courses/     | List courses      |
| POST   | /api/courses/     | Create course     |
| GET    | /api/enrollments/ | List enrollments  |
