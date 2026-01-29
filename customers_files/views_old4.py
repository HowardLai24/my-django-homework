# customers_files/views.py
from django.views.generic import ListView
from .models import CustomerRecord

class CustomerSummaryView(ListView):
    model = CustomerRecord
    template_name = 'customer_list.html'
    context_object_name = 'customers'
    
    # Force all records (no pagination)
    def get_queryset(self):
        return CustomerRecord.objects.all()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['customers'] = self.object_list  # ensure the full list is passed
        return context