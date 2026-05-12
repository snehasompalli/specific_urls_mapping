from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>rohit  is the captain of mi</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>hardik pandey is the vice captain of mi</h1>')