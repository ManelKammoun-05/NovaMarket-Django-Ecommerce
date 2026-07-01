
from django.urls import path
from .views import start_order,payment_success

urlpatterns = [
    path('start_order/', start_order, name='start_order'),
    path(
    'payment-success/<int:order_id>/',
    payment_success,
    name='payment_success'
    ),
    

]