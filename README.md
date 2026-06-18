# Blog API

## Описание

REST API для простого блога, разработанный на Django и Django REST Framework.

Функционал:
- регистрация пользователей
- JWT авторизация
- создание и просмотр постов
- комментарии к постам
- права доступа (только автор может редактировать и удалять свои записи)
- Swagger документация

---

## Технологии

- Python
- Django
- Django REST Framework
- SimpleJWT
- drf-spectacular
- SQLite

---

## Установка и запуск

### Клонировать проект
git clone <repo-url>
cd <project-folder>

### Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows

### Установить зависимости
pip install -r requirements.txt

### Применить миграции
python manage.py makemigrations
python manage.py migrate

### Создать суперпользователя
python manage.py createsuperuser

### Запустить сервер
python manage.py runserver

---

## JWT авторизация

### Получить токен
POST /api/v1/token/

{
  "username": "username",
  "password": "password"
}

### Обновить токен
POST /api/v1/token/refresh/

---

## Эндпоинты

### Посты
GET /api/v1/posts/
POST /api/v1/posts/
GET /api/v1/posts/{id}/
PUT /api/v1/posts/{id}/
DELETE /api/v1/posts/{id}/

### Комментарии
GET /api/v1/posts/{id}/comments/
POST /api/v1/posts/{id}/comments/
PUT /api/v1/comments/{id}/
DELETE /api/v1/comments/{id}/

### Регистрация
POST /api/v1/register/

---

## Документация

Swagger:
GET /api/docs/

Schema:
GET /api/schema/

---

## Права доступа

- Гости могут только читать опубликованные посты
- Только автор может редактировать и удалять свои посты и комментарии
- Создание постов и комментариев только для авторизованных пользователей