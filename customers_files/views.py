
from django.views.generic import ListView
from .models import CustomerRecord

class CustomerSummaryView(ListView):
    model = CustomerRecord
    template_name = 'customer_list.html'
    context_object_name = 'customers'
    paginate_by = None          
