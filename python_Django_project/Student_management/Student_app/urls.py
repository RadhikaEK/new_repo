from django.urls import path
from .import views

urlpatterns=[
    path('msg/',views.msg),
    path('dm/',views.demo),
    path('reg/',views.register),
    path('std/',views.std_reg),
    path('dis/',views.display),
    path('dlt/(?P<pk>\w+)',views.delete_row,name='Remove'),
    path('upt/(?P<pk>\w+)',views.update_details,name='Update')

    
]