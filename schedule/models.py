
from django.db import models


class DayOfWeek(models.IntegerChoices):
    MONDAY = 1, 'Понедельник'
    TUESDAY = 2, 'Вторник'
    WEDNESDAY = 3, 'Среда'
    THURSDAY = 4, 'Четверг'
    FRIDAY = 5, 'Пятница'
    SATURDAY = 6, 'Суббота'


class Subject(models.Model):
    name = models.CharField('Название', max_length=200)
    short_name = models.CharField('Краткое название', max_length=50, blank=True)

    class Meta:
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предметы'
        ordering = ['name']

    def __str__(self):
        return self.short_name or self.name


class Teacher(models.Model):
    last_name = models.CharField('Фамилия', max_length=100)
    first_name = models.CharField('Имя', max_length=100)
    middle_name = models.CharField('Отчество', max_length=100, blank=True)
    user = models.OneToOneField(
        'auth.User',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name='Пользователь'
    )

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        mid = f"{self.middle_name[0]}." if self.middle_name else ""
        return f"{self.last_name} {self.first_name[0]}.{mid}"


class Room(models.Model):
    number = models.CharField('Номер аудитории', max_length=50)
    building = models.CharField('Корпус', max_length=50, blank=True)

    class Meta:
        verbose_name = 'Аудитория'
        verbose_name_plural = 'Аудитории'
        ordering = ['building', 'number']

    def __str__(self):
        return f"{self.building} {self.number}".strip() if self.building else self.number


class Group(models.Model):
    name = models.CharField('Название группы', max_length=50)
    course = models.PositiveSmallIntegerField('Курс', default=1)

    class Meta:
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'
        ordering = ['course', 'name']

    def __str__(self):
        return self.name


class TimeSlot(models.Model):
    number = models.PositiveSmallIntegerField('Номер пары')
    start_time = models.TimeField('Время начала')
    end_time = models.TimeField('Время окончания')

    class Meta:
        verbose_name = 'Временной слот'
        verbose_name_plural = 'Временные слоты'
        ordering = ['number']

    def __str__(self):
        return f"{self.number} пара ({self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')})"


class ScheduleEntry(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, verbose_name='Группа')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name='Предмет')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name='Преподаватель')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name='Аудитория')
    day_of_week = models.PositiveSmallIntegerField(
        'День недели',
        choices=DayOfWeek.choices,
        default=DayOfWeek.MONDAY
    )
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, verbose_name='Время')
    week_type = models.CharField(
        'Тип недели',
        max_length=1,
        choices=[('a', 'Всегда'), ('1', 'Нечётная'), ('2', 'Чётная')],
        default='a'
    )

    class Meta:
        verbose_name = 'Запись расписания'
        verbose_name_plural = 'Записи расписания'
        ordering = ['day_of_week', 'time_slot', 'group']
        constraints = [
            models.UniqueConstraint(
                fields=['group', 'day_of_week', 'time_slot', 'week_type'],
                name='unique_group_time'
            ),
            models.UniqueConstraint(
                fields=['teacher', 'day_of_week', 'time_slot', 'week_type'],
                name='unique_teacher_time'
            ),
            models.UniqueConstraint(
                fields=['room', 'day_of_week', 'time_slot', 'week_type'],
                name='unique_room_time'
            ),
        ]

    def __str__(self):
        day_label = dict(DayOfWeek.choices).get(self.day_of_week, '')
        return f"{self.group} | {self.subject} | {day_label} {self.time_slot}"
