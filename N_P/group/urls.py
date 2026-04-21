from django.urls import path

from group import views



urlpatterns = [
    path('group_list/',views.get_group,name='group-list'),
]