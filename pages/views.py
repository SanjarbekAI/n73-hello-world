import requests
from django.shortcuts import render


def hello_world_view(request):
    return render(request, 'hello.html')


def currency_view(request):
    data = requests.get(url='https://cbu.uz/oz/arkhiv-kursov-valyut/json/')
    context = {
        "currencies": data.json()
    }

    return render(request, 'currency.html', context)
