# Запросы Postman для приложения «Расписание»

**Base URL:** `http://127.0.0.1:8000`

**Авторизация:** API Key → Key: `Authorization`, Value: `Token ваш_токен`

---

## Подготовка

```bash
python manage.py migrate
python manage.py init_schedule
python manage.py createsuperuser
```

Очистка данных: `python manage.py clear_db`

---

## 1. Авторизация

### Получить токен
**POST** `/api/auth/token/`

**Body (JSON):**
```json
{
  "username": "admin",
  "password": "ваш_пароль"
}
```

**Ответ:** `{"token": "c0cdb387c3c52dc80d768a0ed4f796d9d8511726"}`

---

## 2. Группы

### Список групп
**GET** `/api/groups/`

### Создать группу
**POST** `/api/groups/` *(требуется токен)*

**Body (JSON):**
```json
{
  "name": "ИВТ-301",
  "course": 3
}
```

### Получить группу
**GET** `/api/groups/1/`

### Обновить группу
**PUT** `/api/groups/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "name": "ИВТ-302",
  "course": 3
}
```

### Удалить группу
**DELETE** `/api/groups/1/` *(требуется токен)*

---

## 3. Предметы

### Список предметов
**GET** `/api/subjects/`

### Создать предмет
**POST** `/api/subjects/` *(требуется токен)*

**Body (JSON):**
```json
{
  "name": "Программирование",
  "short_name": "Прог"
}
```

### Получить предмет
**GET** `/api/subjects/1/`

### Обновить предмет
**PUT** `/api/subjects/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "name": "Математика",
  "short_name": "Мат"
}
```

### Удалить предмет
**DELETE** `/api/subjects/1/` *(требуется токен)*

---

## 4. Преподаватели

### Список преподавателей
**GET** `/api/teachers/`

### Создать преподавателя
**POST** `/api/teachers/` *(требуется токен)*

**Body (JSON):**
```json
{
  "last_name": "Иванов",
  "first_name": "Иван",
  "middle_name": "Иванович"
}
```

### Получить преподавателя
**GET** `/api/teachers/1/`

### Обновить преподавателя
**PUT** `/api/teachers/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "last_name": "Петров",
  "first_name": "Петр",
  "middle_name": "Сергеевич"
}
```

### Удалить преподавателя
**DELETE** `/api/teachers/1/` *(требуется токен)*

---

## 5. Аудитории

### Список аудиторий
**GET** `/api/rooms/`

### Создать аудиторию
**POST** `/api/rooms/` *(требуется токен)*

**Body (JSON):**
```json
{
  "number": "101",
  "building": "А"
}
```

### Получить аудиторию
**GET** `/api/rooms/1/`

### Обновить аудиторию
**PUT** `/api/rooms/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "number": "102",
  "building": "Б"
}
```

### Удалить аудиторию
**DELETE** `/api/rooms/1/` *(требуется токен)*

---

## 6. Временные слоты

### Список слотов
**GET** `/api/timeslots/`

### Создать слот
**POST** `/api/timeslots/` *(требуется токен)*

**Body (JSON):**
```json
{
  "number": 1,
  "start_time": "08:30:00",
  "end_time": "10:00:00"
}
```

### Получить слот
**GET** `/api/timeslots/1/`

### Обновить слот
**PUT** `/api/timeslots/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "number": 1,
  "start_time": "08:30:00",
  "end_time": "10:00:00"
}
```

### Удалить слот
**DELETE** `/api/timeslots/1/` *(требуется токен)*

---

## 7. Расписание

### Список записей расписания
**GET** `/api/schedule/` *(требуется токен — без авторизации 401)*

### Создать запись расписания
**POST** `/api/schedule/` *(требуется токен)*

**Body (JSON):** *Используйте реальные id из GET-ответов*
```json
{
  "group": 1,
  "subject": 1,
  "teacher": 1,
  "room": 1,
  "day_of_week": 1,
  "time_slot": 1,
  "week_type": "a"
}
```

### Получить запись
**GET** `/api/schedule/1/` *(требуется токен)*

### Обновить запись
**PUT** `/api/schedule/1/` *(требуется токен)*

**Body (JSON):**
```json
{
  "group": 1,
  "subject": 1,
  "teacher": 1,
  "room": 1,
  "day_of_week": 2,
  "time_slot": 2,
  "week_type": "1"
}
```

### Удалить запись
**DELETE** `/api/schedule/1/` *(требуется токен)*

---

## Справочники

### day_of_week
| Значение | День       |
|----------|------------|
| 1        | Понедельник|
| 2        | Вторник    |
| 3        | Среда      |
| 4        | Четверг    |
| 5        | Пятница    |
| 6        | Суббота    |

### week_type
| Значение | Описание   |
|----------|------------|
| `a`      | Всегда     |
| `1`      | Нечётная   |
| `2`      | Чётная     |

---

## Порядок для первого запуска

1. **POST** `/api/auth/token/` — получить токен
2. **POST** `/api/groups/` — создать группу
3. **POST** `/api/subjects/` — создать предмет
4. **POST** `/api/teachers/` — создать преподавателя
5. **POST** `/api/rooms/` — создать аудиторию
6. **GET** `/api/timeslots/` — проверить слоты (если пусто → `python manage.py init_schedule`)
7. **POST** `/api/schedule/` — создать запись (подставить id из шагов 2–6)
