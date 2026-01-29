
from django.views.generic import ListView
from .models import CustomerRecord

class CustomerSummaryView(ListView):
    model = CustomerRecord
    template_name = 'customer_list.html'
    context_object_name = 'customers'

    # The most reliable ways to disable pagination
    paginate_by = None                      # ← this line alone is usually enough
    # OR (stronger version if the above doesn't work)
    # queryset = CustomerRecord.objects.all()