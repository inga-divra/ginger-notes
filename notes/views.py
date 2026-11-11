from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Note


def home(request):
    notes = Note.objects.all()
    return render(request, 'notes/home.html', {'notes': notes})


def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        owner, created = User.objects.get_or_create(username='ginger')

        Note.objects.create(
            owner=owner,
            title=title,
            content=content
        )

    return redirect('home')
