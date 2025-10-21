from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import TODOO

def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        emailid = request.POST.get('email')
        pwd = request.POST.get('pwd')
        my_user = User.objects.create_user(fnm, emailid, pwd)
        my_user.save()
        return redirect('login')
    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        emailid = request.POST.get('email')
        pwd = request.POST.get('pwd')

        try:
            user = User.objects.get(email=emailid)
            username = user.username
        except User.DoesNotExist:
            username = None

        if username:
            user = authenticate(request, username=username, password=pwd)
            if user is not None:
                login(request, user)
                return redirect('todopage')

        return render(request, 'login.html', {'error': 'Invalid email or password'})
    return render(request, 'login.html')


def todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        obj = TODOO(title=title, user=request.user)
        obj.save()
        return redirect('todopage')

    res = TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'res': res})


def edit_task(request, srno):
    task = get_object_or_404(TODOO, srno=srno, user=request.user)
    if request.method == 'POST':
        title = request.POST.get('title')
        task.title = title
        task.save()
        return redirect('todopage')
    return render(request, 'edit.html', {'task': task})


def delete_task(request, srno):
    task = get_object_or_404(TODOO, srno=srno, user=request.user)
    task.delete()
    return redirect('todopage')


def logout_view(request):
    logout(request)
    return redirect('login')
