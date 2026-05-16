from django.core.management.base import BaseCommand
from users.models import User
from projects.models import Project


class Command(BaseCommand):
    help = 'Создаёт тестовых пользователей и проекты'

    def handle(self, *args, **options):
        users_data = [
            {'email': 'alice@example.com', 'name': 'Алиса', 'surname': 'Иванова',
             'about': 'Python разработчик', 'github_url': 'https://github.com/alice'},
            {'email': 'bob@example.com', 'name': 'Боб', 'surname': 'Петров',
             'about': 'Frontend разработчик', 'github_url': 'https://github.com/bob'},
            {'email': 'carol@example.com', 'name': 'Кэрол', 'surname': 'Смирнова',
             'about': 'UX дизайнер', 'github_url': 'https://github.com/carol'},
        ]

        created_users = []
        for data in users_data:
            user, created = User.objects.get_or_create(email=data['email'], defaults=data)
            if created:
                user.set_password('testpass123')
                user.save()
                self.stdout.write(f'Создан пользователь: {user.email}')
            created_users.append(user)

        projects_data = [
            {'name': 'TeamFinder Bot', 'description': 'Телеграм-бот для поиска команды',
             'status': 'open', 'owner': created_users[0]},
            {'name': 'Portfolio Generator', 'description': 'Генератор портфолио по GitHub',
             'status': 'open', 'owner': created_users[0]},
            {'name': 'Budget Tracker', 'description': 'Приложение для учёта расходов',
             'status': 'open', 'owner': created_users[1]},
            {'name': 'Recipe App', 'description': 'Приложение для хранения рецептов',
             'status': 'closed', 'owner': created_users[1]},
            {'name': 'Design System', 'description': 'Библиотека компонентов UI',
             'status': 'open', 'owner': created_users[2]},
        ]

        for data in projects_data:
            project, created = Project.objects.get_or_create(
                name=data['name'], owner=data['owner'],
                defaults={'description': data['description'], 'status': data['status']}
            )
            if created:
                self.stdout.write(f'Создан проект: {project.name}')

        self.stdout.write(self.style.SUCCESS('Тестовые данные созданы! Пароль для всех: testpass123'))
