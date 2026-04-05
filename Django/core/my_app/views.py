from django.shortcuts import render
from .models import PhotoBook


def watch_photo(request):
    photo = PhotoBook.objects.all()
    return render(request,
                  'my_app/index.html',
                  {'photo': photo})