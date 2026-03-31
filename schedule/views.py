
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from .models import Group, ScheduleEntry, Subject, Teacher, Room, TimeSlot, DayOfWeek
from .forms import RegisterForm
from .serializers import (
    ScheduleEntrySerializer, GroupSerializer, SubjectSerializer,
    TeacherSerializer, RoomSerializer, TimeSlotSerializer
)


def index(request):
    groups = Group.objects.all().order_by('course', 'name')
    return render(request, 'schedule/index.html', {'groups': groups})


class ScheduleListView(LoginRequiredMixin, ListView):
    model = ScheduleEntry
    template_name = 'schedule/schedule.html'
    context_object_name = 'entries'
    pk_url_kwarg = 'group_id'

    def get_queryset(self):
        group = get_object_or_404(Group, pk=self.kwargs['group_id'])
        return ScheduleEntry.objects.filter(group=group).select_related(
            'subject', 'teacher', 'room', 'time_slot'
        ).order_by('day_of_week', 'time_slot__number')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['group'] = get_object_or_404(Group, pk=self.kwargs['group_id'])
        context['time_slots'] = TimeSlot.objects.all().order_by('number')
        return context


def register(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def schedule_by_day(request, group_id):
    group = get_object_or_404(Group, pk=group_id)
    day_labels = dict(DayOfWeek.choices)
    schedule_data = []
    for day_num, day_label in DayOfWeek.choices:
        entries = ScheduleEntry.objects.filter(
            group=group, day_of_week=day_num
        ).select_related('subject', 'teacher', 'room', 'time_slot').order_by('time_slot__number')
        schedule_data.append((day_label, list(entries)))
    return render(request, 'schedule/schedule_by_day.html', {
        'group': group,
        'schedule_data': schedule_data,
    })


class ScheduleEntryViewSet(viewsets.ModelViewSet):
    queryset = ScheduleEntry.objects.all()
    serializer_class = ScheduleEntrySerializer
    permission_classes = [IsAuthenticated]


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TimeSlotViewSet(viewsets.ModelViewSet):
    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
