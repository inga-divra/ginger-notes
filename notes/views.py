
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

from .models import Note


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'notes/register.html', {'form': form})


@login_required
def home(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'notes/home.html', {'notes': notes})


@login_required
def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        Note.objects.create(
            owner=request.user,
            title=title,
            content=content
        )

    return redirect('home')

# FLAW 1: Broken Access Control (OWASP A01:2021)


@login_required
def note_detail(request, note_id):
    # FLAW 1: Missing ownership check.
    note = get_object_or_404(Note, id=note_id)
    # FIX: Check note ownership.
    # note = get_object_or_404(Note, id=note_id, owner=request.user)

    return render(request, 'notes/detail.html', {'note': note})
