from django.shortcuts import render

from .models import Group


# Create your views here.

def get_group(request):
    groups = Group.objects.all()
    context = {
        'groups': groups,
    }
    return render(request, 'course/group_list.html', context)
