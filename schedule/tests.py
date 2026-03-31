
from datetime import time
from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import ScheduleEntry, Group, Subject, Teacher, Room, TimeSlot, DayOfWeek

User = get_user_model()


class ScheduleModelTest(TestCase):
    def setUp(self):
        self.group = Group.objects.create(name='ИВТ-202', course=2)
        self.subject = Subject.objects.create(name='Программирование', short_name='Прог')
        self.teacher = Teacher.objects.create(
            last_name='Иванов', first_name='Иван', middle_name='Иванович'
        )
        self.room = Room.objects.create(number='101', building='А')
        self.time_slot = TimeSlot.objects.create(
            number=1,
            start_time=time(8, 30),
            end_time=time(10, 0)
        )

    def test_create_schedule_entry(self):
        entry = ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=self.teacher,
            room=self.room,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='a'
        )
        self.assertEqual(entry.group.name, 'ИВТ-202')
        self.assertEqual(entry.day_of_week, DayOfWeek.MONDAY)
        self.assertEqual(str(entry), f"{self.group} | {self.subject} | Понедельник {self.time_slot}")

    def test_unique_group_time_constraint(self):
        ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=self.teacher,
            room=self.room,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='a'
        )
        teacher2 = Teacher.objects.create(last_name='Петров', first_name='Петр', middle_name='')
        room2 = Room.objects.create(number='102', building='А')
        with self.assertRaises(Exception):
            ScheduleEntry.objects.create(
                group=self.group,
                subject=self.subject,
                teacher=teacher2,
                room=room2,
                day_of_week=DayOfWeek.MONDAY,
                time_slot=self.time_slot,
                week_type='a'
            )

    def test_unique_teacher_time_constraint(self):
        ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=self.teacher,
            room=self.room,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='a'
        )
        group2 = Group.objects.create(name='ИВТ-201', course=2)
        room2 = Room.objects.create(number='102', building='А')
        with self.assertRaises(Exception):
            ScheduleEntry.objects.create(
                group=group2,
                subject=self.subject,
                teacher=self.teacher,
                room=room2,
                day_of_week=DayOfWeek.MONDAY,
                time_slot=self.time_slot,
                week_type='a'
            )

    def test_unique_room_time_constraint(self):
        ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=self.teacher,
            room=self.room,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='a'
        )
        teacher2 = Teacher.objects.create(last_name='Петров', first_name='Петр', middle_name='')
        group2 = Group.objects.create(name='ИВТ-201', course=2)
        with self.assertRaises(Exception):
            ScheduleEntry.objects.create(
                group=group2,
                subject=self.subject,
                teacher=teacher2,
                room=self.room,
                day_of_week=DayOfWeek.MONDAY,
                time_slot=self.time_slot,
                week_type='a'
            )

    def test_odd_even_weeks_can_overlap(self):
        ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=self.teacher,
            room=self.room,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='1'
        )
        room2 = Room.objects.create(number='102', building='А')
        teacher2 = Teacher.objects.create(last_name='Петров', first_name='Петр', middle_name='')
        entry2 = ScheduleEntry.objects.create(
            group=self.group,
            subject=self.subject,
            teacher=teacher2,
            room=room2,
            day_of_week=DayOfWeek.MONDAY,
            time_slot=self.time_slot,
            week_type='2'
        )
        self.assertEqual(entry2.week_type, '2')


class ModelStrTest(TestCase):
    def test_subject_str_with_short_name(self):
        s = Subject.objects.create(name='Математика', short_name='Мат')
        self.assertEqual(str(s), 'Мат')

    def test_subject_str_without_short_name(self):
        s = Subject.objects.create(name='Математика', short_name='')
        self.assertEqual(str(s), 'Математика')

    def test_teacher_str(self):
        t = Teacher.objects.create(last_name='Петров', first_name='Петр', middle_name='Сергеевич')
        self.assertEqual(str(t), 'Петров П.С.')

    def test_teacher_str_without_middle_name(self):
        t = Teacher.objects.create(last_name='Петров', first_name='Петр', middle_name='')
        self.assertEqual(str(t), 'Петров П.')

    def test_room_str_with_building(self):
        r = Room.objects.create(number='101', building='А')
        self.assertEqual(str(r), 'А 101')

    def test_room_str_without_building(self):
        r = Room.objects.create(number='101', building='')
        self.assertEqual(str(r), '101')


class ViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.group = Group.objects.create(name='ИВТ-301', course=3)
        self.user = User.objects.create_user(username='viewer', password='test-pass-123')

    def test_index_page_returns_200(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)

    def test_index_anonymous_does_not_show_groups(self):
        response = self.client.get(reverse('index'))
        self.assertNotContains(response, 'ИВТ-301')
        self.assertContains(response, 'войдите в систему')

    def test_index_shows_groups_when_logged_in(self):
        self.client.login(username='viewer', password='test-pass-123')
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'ИВТ-301')

    def test_schedule_page_redirects_anonymous_to_login(self):
        response = self.client.get(reverse('schedule', kwargs={'group_id': self.group.id}))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_schedule_page_returns_200_when_logged_in(self):
        self.client.login(username='viewer', password='test-pass-123')
        response = self.client.get(reverse('schedule', kwargs={'group_id': self.group.id}))
        self.assertEqual(response.status_code, 200)

    def test_schedule_page_404_for_invalid_group(self):
        self.client.login(username='viewer', password='test-pass-123')
        response = self.client.get(reverse('schedule', kwargs={'group_id': 99999}))
        self.assertEqual(response.status_code, 404)


class APITest(TestCase):
    def setUp(self):
        self.client = Client()
        Group.objects.create(name='ИВТ-101', course=1)

    def test_group_list_api_returns_200(self):
        response = self.client.get('/api/groups/')
        self.assertEqual(response.status_code, 200)

    def test_group_list_api_returns_data(self):
        response = self.client.get('/api/groups/')
        data = response.json()
        self.assertIn('results', data)
        self.assertEqual(len(data['results']), 1)
        self.assertEqual(data['results'][0]['name'], 'ИВТ-101')

    def test_schedule_api_requires_authentication(self):
        response = self.client.get('/api/schedule/')
        self.assertIn(response.status_code, (401, 403))
