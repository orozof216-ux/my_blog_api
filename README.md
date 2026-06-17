# Blog API (Django REST Framework)

## 📌 Описание проекта
Простой REST API для блога с постами и комментариями.  
Реализована авторизация через JWT и документация Swagger.

---

## 🚀 Как запустить проект

### 1. Клонировать проект
git clone <your-repo-url>

### 2. Перейти в папку проекта
cd my_blog_api

### 3. Создать виртуальное окружение
python -m venv venv

### 4. Активировать виртуальное окружение
source venv/bin/activate

### 5. Установить зависимости
pip install django djangorestframework djangorestframework-simplejwt drf-spectacular

### 6. Сделать миграции
python manage.py migrate

### 7. Запустить сервер
python manage.py runserver

---

## 🔐 Авторизация (JWT)

### Получить токен
POST /api/v1/token/

```json
{
  "username": "your_username",
  "password": "your_password"
}