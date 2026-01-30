from django.urls import path
from . import views

urlpatterns=[
    path('',views.register,name='register'),
    path('list',views.list_display,name='list'),
    path('single/<int:id>',views.single,name='single'),
    path('edit/<int:pk>',views.update,name='edit'),
    path('del/<int:id>',views.delete,name='del'),
    path('his',views.his,name='history'),
   
]