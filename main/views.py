from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Brand, Car


def car_list(request):
    cars = Car.objects.all()
    return render(request, 'car_list.html', {'cars':cars})


@login_required
def create_car(request):
    if request.method == 'POST':
        Car.objects.create(
            brand_id = request.POST.get('brand'),
            model = request.POST.get('model'),
            year = request.POST.get('year'),
            price = request.POST.get('price'),
            photo = request.FILES.get('photo'),
        )
        return redirect('car_list')
    return render(request, 'create_car.html',{'brands': Brand.objects.all()})

