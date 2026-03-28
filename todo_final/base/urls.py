from django.urls import path
from . import views

urlpatterns=[
    path('home',views.home,name='home'),
    path('add',views.add,name='add'),
    path('edit <int:id>',views.edit,name='edit'),
    path('dele <int:id>',views.dele,name='dele'),

    path('history',views.history,name='history'),
    path('restore <int:id>',views.restore,name='restore'),
    path('restore_all',views.restore_all,name='restore_all'),
    path('dele_pre <int:id>',views.dele_pre,name='dele_pre'),
    path('dele_all ',views.dele_all,name='dele_all'),
]