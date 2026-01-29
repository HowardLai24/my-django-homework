from django.urls import path
from .views import CustomerSummaryView 

urlpatterns = [
    path('', CustomerSummaryView.as_view(), name='customer-list'),
    path('list/', CustomerSummaryView.as_view(), name='customer-list'),
]