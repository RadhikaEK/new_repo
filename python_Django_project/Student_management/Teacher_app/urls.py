from django.urls import path
from .import views



urlpatterns=[
    path('home/',views.home_page,name='home'),
    path('login/',views.login_page),
    path('success/',views.success),
    path('success/',views.success),
    path('sig/',views.signup)

]