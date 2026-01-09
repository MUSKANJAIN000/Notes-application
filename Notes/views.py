from django.shortcuts import render,redirect
from . forms import Loginform,Registrationform,Notesform
from django.contrib import  messages
from .models import Notes,Subject
from django.contrib.auth import logout
from django.contrib.auth import authenticate, login

# Create your views here.

def home(request):
    subjects = Subject.objects.prefetch_related('topics')
    return render(request,'home.html',{'subjects':subjects})

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def login_view(request):
    if request.method == "POST":
        form = Loginform(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')  
            else:
                messages.error(request, "Invalid username or password")
    else:
        form = Loginform()
    return render(request, "login.html", {"form": form})


def registration(request):
    if request.method == "POST":
        form = Registrationform(request.POST)
        if form.is_valid():
            form.save()   
            messages.success(request, "User created successfully")
            return redirect('login')
    else:
        form = Registrationform()
    return render(request, 'register.html', {"form": form})

def add_notes(request):
    if request.method == "POST":
        form = Notesform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Note added successfully!")
            return redirect('all_notes')
    else:
        form = Notesform()
    notes = Notes.objects.all().order_by('-created_at') 
    return render(request, 'add_notes.html', {'form': form, 'notes': notes})


def edit_note(request, id):
    note = Notes.objects.filter(id=id).first()
    if not note:
        return redirect('all_notes')

    if request.method == "POST":
        form = Notesform(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('all_notes')
    else:
        form = Notesform(instance=note)

    return render(request, 'edit_note.html', {'form': form})

def delete_note(request, id):
    note = Notes.objects.filter(id=id).first()
    if note:
        note.delete()
        messages.success(request,"Notes deleted successfully")
    return redirect('all_notes')


def all_notes(request):
    notes = Notes.objects.all().order_by('-created_at')
    return render(request, 'all_notes.html', {'notes': notes})



def user_logout(request):
    logout(request)  
    return redirect('login')

def subject_notes(request, subject_id):
    subject = Subject.objects.get(id=subject_id)
    notes = Notes.objects.filter(subject=subject)

    return render(request, 'subject_notes.html', {
        'subject': subject,
        'notes': notes
    })

def topic_notes(request, topic_id):
    notes = Notes.objects.filter(topic__id=topic_id)
    return render(request, 'notes.html', {'notes': notes})


