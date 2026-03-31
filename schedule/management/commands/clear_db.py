
from django.core.management.base import BaseCommand
from django.db import connection
from schedule.models import ScheduleEntry, Group, Subject, Teacher, Room, TimeSlot


def _reset_sqlite_autoincrement_for_models(model_classes):
    if connection.vendor != 'sqlite':
        return
    qn = connection.ops.quote_name
    with connection.cursor() as cursor:
        for model in model_classes:
            table = model._meta.db_table
            cursor.execute(
                f"DELETE FROM {qn('sqlite_sequence')} WHERE {qn('name')} = %s",
                [table],
            )


class Command(BaseCommand):
    help = 'Очистить все данные приложения Расписание (группы, предметы, преподаватели, аудитории, слоты, записи)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--all',
            action='store_true',
            help='Очистить всю БД (включая пользователей) — аналог flush',
        )

    def handle(self, *args, **options):
        if options['all']:
            from django.core.management import call_command
            call_command('flush', '--no-input')
            self.stdout.write(self.style.SUCCESS('Вся БД очищена (flush)'))
            return

        deleted_entries = ScheduleEntry.objects.count()
        ScheduleEntry.objects.all().delete()

        Group.objects.all().delete()
        Subject.objects.all().delete()
        Teacher.objects.all().delete()
        Room.objects.all().delete()
        TimeSlot.objects.all().delete()

        _reset_sqlite_autoincrement_for_models(
            [ScheduleEntry, Group, Subject, Teacher, Room, TimeSlot]
        )

        self.stdout.write(self.style.SUCCESS(
            f'Данные расписания очищены (удалено записей: {deleted_entries})'
        ))
