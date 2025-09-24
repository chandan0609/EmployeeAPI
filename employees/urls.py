from django.urls import path
from .views import EmployeeListCreateView, EmployeeRetrieveUpdateDeleteView
 
urlpatterns = [
   path('employees/', EmployeeListCreateView.as_view(), name='employee-list'),
  path('employees/<int:pk>/', EmployeeRetrieveUpdateDeleteView.as_view(), name='employee-detail'),
]