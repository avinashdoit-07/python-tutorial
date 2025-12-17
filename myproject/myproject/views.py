from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse('hello this is response parent response')
    return render(request,'index.html')