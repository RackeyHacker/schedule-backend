
from django.contrib import admin
from .models import Subject, Teacher, Room, Group, TimeSlot, ScheduleEntry


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_name']
    search_fields = ['name', 'short_name']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'middle_name', 'user']
    search_fields = ['last_name', 'first_name']


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['number', 'building']
    search_fields = ['number', 'building']


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'course']
    list_filter = ['course']


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['number', 'start_time', 'end_time']


@admin.register(ScheduleEntry)
class ScheduleEntryAdmin(admin.ModelAdmin):
    list_display = ['group', 'subject', 'teacher', 'room', 'day_of_week', 'time_slot', 'week_type']
    list_filter = ['day_of_week', 'group', 'week_type']
    raw_id_fields = ['group', 'subject', 'teacher', 'room', 'time_slot']
