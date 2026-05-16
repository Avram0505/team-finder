# TeamFinder

Платформа для поиска участников в проекты. **Вариант 1**: Избранное и фильтрация пользователей.

## Быстрый старт (Docker Compose)

### 1. Создать `.env`

```bash
cp .env_example .env
```

Отредактировать `.env`:
```
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
POSTGRES_DB=team_finder
POSTGRES_USER=team_finder
POSTGRES_PASSWORD=team_finder
POSTGRES_HOST=db
POSTGRES_PORT=5432
TASK_VERSION=1
```

### 2. Запустить

```bash
docker-compose up --build -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
docker-compose exec web python manage.py create_test_data
```

Приложение: http://localhost:8000  
Админка: http://localhost:8000/admin

## Тестовые пользователи

| Email | Пароль |
|---|---|
| alice@example.com | testpass123 |
| bob@example.com | testpass123 |
| carol@example.com | testpass123 |

## Функциональность (Вариант 1)

- Регистрация / вход / выход / смена пароля
- Главная: список проектов, пагинация 12 шт.
- Страница проекта: участие, завершение, поделиться
- Профиль: просмотр, редактирование, аватар
- Список пользователей с пагинацией
- **Избранное**: добавление/удаление, отдельная страница
- **Фильтрация**: авторы избранных, авторы проектов участия, лайкнувшие мои, участники моих
