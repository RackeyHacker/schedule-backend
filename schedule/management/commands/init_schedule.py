
from django.core.management.base import BaseCommand
from schedule.models import TimeSlot
from datetime import time


class Command(BaseCommand):
    help = 'Инициализация временных слотов'

    def handle(self, *args, **options):
        slots = [
            (1, time(8, 30), time(10, 0)),
            (2, time(10, 10), time(11, 40)),
            (3, time(12, 0), time(13, 30)),
            (4, time(13, 40), time(15, 10)),
            (5, time(15, 20), time(16, 50)),
            (6, time(17, 0), time(18, 30)),
        ]
        for num, start, end in slots:
            TimeSlot.objects.get_or_create(number=num, defaults={'start_time': start, 'end_time': end})

        self.stdout.write(self.style.SUCCESS('Инициализация завершена'))
