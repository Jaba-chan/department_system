from django.shortcuts import get_object_or_404, render

from .models import Teacher


def dashboard(request):
    teachers = Teacher.objects.all().select_related("workplace__room")
    context = {
        "teachers_count": teachers.count(),
        "fulltime_count": teachers.filter(rate__gte=1.0).count(),
        "parttime_count": teachers.filter(rate__lt=1.0).count(),
        "teachers": teachers[:10],
    }
    return render(request, "department/dashboard.html", context)


def teacher_list(request):
    teachers = Teacher.objects.all().select_related("workplace__room")
    return render(request, "department/teacher_list.html", {"teachers": teachers})


def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(request, "department/teacher_detail.html", {"teacher": teacher})


