from django.urls import path
from .views import *

urlpatterns = [
    path('', StudentListCreateView.as_view(), name='home'),
    path('edit/<int:id>/', StudentUpdateView.as_view(), name='edit'),
    path('delete/<int:id>/', StudentDeleteView.as_view(), name='delete'),
]