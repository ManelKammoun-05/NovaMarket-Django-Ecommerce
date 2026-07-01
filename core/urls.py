from django.contrib.auth import views
from django.urls import path
from core.views import frontpage, shop,signup,logout_user, myaccount, edit_myaccount,about,contact
from product.views import product


urlpatterns = [
    path('', frontpage, name='frontpage'),
    path('logout/', logout_user, name='logout'),
    path('signup/', signup, name='signup'),
    path('login/', views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('myaccount/', myaccount, name="myaccount"),
    path('myaccount/edit', edit_myaccount, name="edit_myaccount"),
    path('shop/', shop, name='shop'),
    path('shop/<slug:slug>/', product, name='product'),
    path('about/',about, name='about'),
    path('contact/',contact, name='contact'),
]