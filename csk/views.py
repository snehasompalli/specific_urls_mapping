from django.shortcuts import render


# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MS Dhoni is the captain of csk</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>Raina is the vice captain of csk</h1>')