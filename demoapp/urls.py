from django.urls import path

from . import views

urlpatterns=[
    path('',views.index,name='function1'),
    path('add',views.product_add,name='function2'),
    path('read',views.product_read,name='function3'),


]