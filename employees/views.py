from rest_framework import generics
from .models import Employee
from .serializers import EmployeeSerializer
 
# List all employees & create a new one
class EmployeeListCreateView(generics.ListCreateAPIView):
   queryset = Employee.objects.all()
   serializer_class = EmployeeSerializer
 
# Retrieve, update, delete a single employee
class EmployeeRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
   queryset = Employee.objects.all()
   serializer_class = EmployeeSerializer
