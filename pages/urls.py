from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('contacts/', TemplateView.as_view(template_name='contacts.html'), name='contacts'),
    path('payment/', TemplateView.as_view(template_name='payment.html'), name='payment'),
    path('portfolio/', TemplateView.as_view(template_name='portfolio.html'), name='portfolio'),
    path('skills/', TemplateView.as_view(template_name='skills.html'), name='skills'),
]