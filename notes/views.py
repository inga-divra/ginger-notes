
from .models import Note, VaultEntry
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()
# FIX for FLAW 2: Initialize Fernet using a key stored outside the database.
# fernet = Fernet(os.environ['VAULT_KEY'].encode())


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
# The application retrieves notes by ID without checking ownership.
# Any logged-in user can access another user's private notes
# by changing the note ID in the URL.

@login_required
def note_detail(request, note_id):
    # VULNERABLE: No ownership verification.
    note = get_object_or_404(Note, id=note_id)
    # FIX: Check note ownership.
    # note = get_object_or_404(Note, id=note_id, owner=request.user)

    return render(request, 'notes/detail.html', {'note': note})


# FLAW 2: Cryptographic Failures (OWASP A02:2021)
# Recovery codes are stored in plaintext without encryption.
# Anyone with access to the database can read these sensitive codes.

@login_required
def vault(request):
    if request.method == 'POST':
        label = request.POST.get('label')
        secret = request.POST.get('secret')

        # VULNERABLE: Store recovery code without encryption.
        VaultEntry.objects.create(
            owner=request.user,
            label=label,
            secret=secret
        )

        # FIX: Encrypt the recovery code before saving.
        # encrypted = fernet.encrypt(secret.encode()).decode()
        # VaultEntry.objects.create(
        #     owner=request.user,
        #     label=label,
        #     secret=encrypted
        # )

        return redirect('vault')

    entries = VaultEntry.objects.filter(owner=request.user)

    # FIX: Decrypt stored codes before displaying them.
    # for entry in entries:
    #     entry.secret = fernet.decrypt(entry.secret.encode()).decode()

    return render(request, 'notes/vault.html', {'entries': entries})
