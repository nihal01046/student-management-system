from django.urls import path
from .views import home, add_students, delete_student,update_student

urlpatterns = [
    path('home/', home, name='home'),
    path('', home, name='home'),
    path('add/', add_students, name='add_students'),

    # delete url
    path('delete/<int:id>/', delete_student, name='delete_student'),
    path('update/<int:id>/', update_student, name='update_student'),
]