from django.conf.urls import url

from . import views

app_name = "department"

urlpatterns = [
    url(r"^$", views.dashboard, name="dashboard"),
    url(r"^teachers/$", views.teacher_list, name="teacher_list"),
    url(r"^teachers/(?P<pk>\d+)/$", views.teacher_detail, name="teacher_detail"),
]

