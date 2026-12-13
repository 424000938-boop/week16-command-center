from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import EntryForm
from .models import Entry

def guestbook(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('guestbook')
    else:
        form = EntryForm()

    entries = Entry.objects.order_by('-created_at')
    return render(request, 'guestbook.html', {'form': form, 'entries': entries})

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def login_view(request):
    error = None
    if request.method == 'POST':
        uname = request.POST['username']
        pwd = request.POST['password']
        user = authenticate(request, username=uname, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        error = 'Invalid username or password.'
    return render(request, 'login.html', {'error': error})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')

def status(request):
    latest = Entry.objects.order_by('-created_at').first()
    return JsonResponse({
        "status": "ok",
        "entry_count": Entry.objects.count(),
        "latest_entry_time": latest.created_at.strftime("%Y-%m-%d %H:%M") if latest else "No entries yet",
    })