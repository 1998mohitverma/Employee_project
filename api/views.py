from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer
import pandas as pd
from django.db.models import Q
import pdb
# Create your views here.


class EmployeeView(APIView):
    def get(self, request):
        name = request.query_params.get('name')
        email = request.query_params.get('email')
        profile = request.query_params.get('profile')
        department = request.query_params.get('department')
        managername = request.query_params.get('manager')

        if name:
            employees = Employee.objects.filter(name__icontains=name)
        elif email:
            employees = Employee.objects.filter(email__icontains=email)
        elif profile:
            employees = Employee.objects.filter(profile__icontains=profile)
        elif department:
            employees = Employee.objects.filter(department__icontains=department)
        elif managername:
            employees = Employee.objects.filter(managername__icontains=managername)
        else:
            employees = Employee.objects.all()
        
        serializer = EmployeeSerializer(employees, many=True)
        return Response({'message': 'Employee Record Fetched Successfully','Total Records': employees.count(), 'data': serializer.data})
    
    def post(self, request):
        print("inside post request ----------------- ")
        data = request.data
        serializer = EmployeeSerializer(data=data)
        print(f"Serializer : {serializer}")
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'successfully'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeBulkUpload(APIView):
    def post(self, request):
        print(f"Request : {request} ------------------------------ ")
        file = request.FILES.get('file')
        if not file:
            return Response({'error': 'CSV File Required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            df = pd.read_csv(file)
            # print(f"Df : {df}")
            # print(f"Df : {df.head(50)} | len : {len(df)}")
            # print("Exatc details = ",df.columns.tolist())
            # df = df.drop_duplicates(subset=['Email'], keep='last')
            # print(f"final : {len(df)}")
            # return Response({'message': 'bulk insertion successfully'},status=status.HTTP_201_CREATED)
            employees = [
                Employee(
                   name = raw["name"],
                   email = raw["email"],
                   profile = raw["profile"],
                   department = raw["department"],
                   address = raw["address"],
                   salary = raw["salary"],
                   joiningdate = raw["joiningdate"],
                   managername = raw["managername"]
                )
                for index, raw in df.iterrows()
            ]
            print(f"employee bulk : {employees}")
            # pdb.set_trace()
            Employee.objects.bulk_create(employees)
            return Response({'message': 'bulk insertion successfully'},status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class EmployeeDetailView(APIView):
    def get_object(self, pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return None

    # GET employee by ID
    def get(self, request, pk):
        print(f"Request : {request} | pk : {pk}")
        employee = self.get_object(pk)
        if not employee:
            return Response({"error": "Not found"}, status=404)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    # PUT update employee
    def put(self, request, pk):
        employee = self.get_object(pk)
        if not employee:
            return Response({"error": "Not found"}, status=404)
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    # DELETE employee
    def delete(self, request, pk):
        employee = self.get_object(pk)
        if not employee:
            return Response({"error": "Not found"}, status=404)
        employee.delete()
        return Response({"message": "Deleted"}, status=204)
    
# class EmployeeSearchAPI(APIView):
#     def get(self, request):
#         name = request.query_params('name')
#         email = 