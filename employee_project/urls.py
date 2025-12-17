"""
URL configuration for employee_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from api.views import EmployeeView, EmployeeBulkUpload, EmployeeDetailView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('employees/', EmployeeView.as_view()),
    path('bulk/', EmployeeBulkUpload.as_view()),
    path('employees/<int:pk>/', EmployeeDetailView.as_view())
]


'''
post : http://127.0.0.1:8000/employees/
    {
    "name":"mohit verma",
    "email":"mohit.v@gmail.com",
    "profile":"Python Developer",
    "department":"IT",
    "address":"E-520, 20 Feet Road, S.G.M Nagar, Faridabad 121001",
    "salary":50000,
    "joiningdate":"2022-02-08",
    "managername":"Sandeep"
}

get : http://127.0.0.1:8000/employees/ or http://127.0.0.1:8000/employees/?name=mohit verma

put or delete : http://127.0.0.1:8000/employees/10002/

post for bulk insertion : http://127.0.0.1:8000/bulk/
'''