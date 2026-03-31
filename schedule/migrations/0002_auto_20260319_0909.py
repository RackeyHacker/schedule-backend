from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('schedule', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='scheduleentry',
            options={'ordering': ['day_of_week', 'time_slot', 'group'], 'verbose_name': 'Запись расписания', 'verbose_name_plural': 'Записи расписания'},
        ),
        migrations.AddField(
            model_name='scheduleentry',
            name='day_of_week',
            field=models.PositiveSmallIntegerField(choices=[(1, 'Понедельник'), (2, 'Вторник'), (3, 'Среда'), (4, 'Четверг'), (5, 'Пятница'), (6, 'Суббота')], default=1, verbose_name='День недели'),
        ),
        migrations.AddField(
            model_name='teacher',
            name='user',
            field=models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL, verbose_name='Пользователь'),
        ),
        migrations.AlterUniqueTogether(
            name='scheduleentry',
            unique_together=set(),
        ),
        migrations.AddConstraint(
            model_name='scheduleentry',
            constraint=models.UniqueConstraint(fields=('group', 'day_of_week', 'time_slot', 'week_type'), name='unique_group_time'),
        ),
        migrations.AddConstraint(
            model_name='scheduleentry',
            constraint=models.UniqueConstraint(fields=('teacher', 'day_of_week', 'time_slot', 'week_type'), name='unique_teacher_time'),
        ),
        migrations.AddConstraint(
            model_name='scheduleentry',
            constraint=models.UniqueConstraint(fields=('room', 'day_of_week', 'time_slot', 'week_type'), name='unique_room_time'),
        ),
        migrations.RemoveField(
            model_name='scheduleentry',
            name='day',
        ),
        migrations.DeleteModel(
            name='DayOfWeek',
        ),
    ]
