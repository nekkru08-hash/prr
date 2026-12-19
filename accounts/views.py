from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout



def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None
        if not username or not password:
            error = 'NOT BE EMPTY'
        elif password != password2:
            error = 'Password ne sovpadaet'
        elif User.objects.filter(username=username).exists():
            error = 'Name was taken'

        if error:
            return render(request, 'acc/register.html', {'error':error, 'username':username})

        User.objects.create_user(username=username, password=password)
        return redirect ('login')
    return render (request, 'acc/register.html')
# -------------------------------------------------------------


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is None:
            return render(request, 'acc/login.html', {'error': 'Not tru password or username' , 'username':username})

        login(request, user)
        return redirect('car_list')
    return render(request, 'acc/login.html')


# ----------------------------------------------------------------


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')
