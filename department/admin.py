from django.contrib import admin

from .models import (
    Room,
    Workplace,
    Teacher,
    Discipline,
    TeacherDiscipline,
    DutyType,
    DutyAssignment,
)


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "floor", "notes")
    search_fields = ("name", "notes")


@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    list_display = ("room", "code", "computer_available")
    list_filter = ("room", "computer_available")
    search_fields = ("room__name", "code")


class TeacherDisciplineInline(admin.TabularInline):
    model = TeacherDiscipline
    extra = 1


class DutyAssignmentInline(admin.TabularInline):
    model = DutyAssignment
    extra = 1


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "middle_name", "position", "rate", "workplace")
    list_filter = ("position",)
    search_fields = ("last_name", "first_name", "middle_name")
    inlines = [TeacherDisciplineInline, DutyAssignmentInline]


@admin.register(Discipline)
class DisciplineAdmin(admin.ModelAdmin):
    list_display = ("name", "code")
    search_fields = ("name", "code")


@admin.register(DutyType)
class DutyTypeAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(DutyAssignment)
class DutyAssignmentAdmin(admin.ModelAdmin):
    list_display = ("teacher", "duty_type", "start_date", "end_date", "comment")
    list_filter = ("duty_type",)
    search_fields = ("teacher__last_name", "teacher__first_name", "comment")


