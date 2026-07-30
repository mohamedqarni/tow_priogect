from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
# from django.http import HttpResponse 
from datetime import date


def index(request):
    
    return HttpResponse(
        f"My name is Mohamed Qarni Yahya<br>"
        f"Today's date is {date.today()}"
    )
  