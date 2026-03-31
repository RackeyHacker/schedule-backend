
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/schedule', views.ScheduleEntryViewSet, basename='schedule-api')
router.register(r'api/groups', views.GroupViewSet, basename='group-api')
router.register(r'api/subjects', views.SubjectViewSet, basename='subject-api')
router.register(r'api/teachers', views.TeacherViewSet, basename='teacher-api')
router.register(r'api/rooms', views.RoomViewSet, basename='room-api')
router.register(r'api/timeslots', views.TimeSlotViewSet, basename='timeslot-api')

urlpatterns = [
    path('', views.index, name='index'),
    path('group/<int:group_id>/', views.ScheduleListView.as_view(), name='schedule'),
    path('group/<int:group_id>/by-day/', views.schedule_by_day, name='schedule_by_day'),
    path('', include(router.urls)),
]
