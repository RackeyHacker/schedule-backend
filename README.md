# Расписание

Серверная часть веб-приложения для управления расписанием учебных занятий.

## Технологии

- Python 3.10+
- Django 4.2+
- Django REST Framework 3.14+
- SQLite

## Установка

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py init_schedule
python manage.py createsuperuser
```

## Запуск

```bash
python manage.py runserver
```

- Веб-интерфейс: http://127.0.0.1:8000/
- Админ-панель: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/

## Команды

| Команда | Описание |
|---------|----------|
| `python manage.py init_schedule` | Создать временные слоты |
| `python manage.py clear_db` | Очистить данные расписания |
| `python manage.py clear_db --all` | Очистить всю БД |
| `python manage.py test schedule` | Запустить тесты |

## API

Авторизация: `POST /api/auth/token/` с `username` и `password`. Ответ: `{"token": "..."}`.

Для POST/PUT/DELETE добавьте заголовок: `Authorization: Token ваш_токен`

Эндпоинты: `/api/groups/`, `/api/subjects/`, `/api/teachers/`, `/api/rooms/`, `/api/timeslots/`, `/api/schedule/`

Подробные запросы и примеры body — в [POSTMAN.md](POSTMAN.md).

## Структура

```
backend/
├── manage.py
├── schedule_backend/
├── schedule/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── templates/
└── templates/
```
