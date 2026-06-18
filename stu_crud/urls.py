from django.contrib import admin
from django.urls import path 
from stu_crud import views



urlpatterns = [
    path("", views.homepage, name="homepage"), 
    path("add-student/", views.add_student, name="add-student"), 
    path("details/<int:id>/",views.details,name="details"),
    path("delete_student/<int:id>/",views.delete_student,name="delete_student"),
    path("api/students/" , views.StudentListCreateAPI.as_view() ,name = "Student-list-create-API" ),
    path("api/students/<int:id>/" , views.StudentRetrieveUpdateDeleteAPI.as_view() , name = "StudentRetrieveUpdateDeleteAPI"),\
    path("update/<int:id>/" , views.update , name = "update")
]
