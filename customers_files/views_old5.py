# customers_files/views.py
from django.views.generic import ListView
from .models import CustomerRecord

class CustomerSummaryView(ListView):
    model = CustomerRecord
    template_name = 'customer_list.html'
    context_object_name = 'customers'

    # 1. Explicitly disable pagination
    paginate_by = None

    # 2. Force queryset to return everything
    def get_queryset(self):
        return CustomerRecord.objects.all()

    # 3. Override context so template always gets the full list
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Make sure the template gets the unpaginated list
        context['customers'] = self.get_queryset()
        
        # Prevent any pagination variables from appearing
        context['is_paginated'] = False
        context['page_obj'] = None
        context['paginator'] = None
        
        return context