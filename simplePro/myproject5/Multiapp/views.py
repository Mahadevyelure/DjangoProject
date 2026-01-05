from django.shortcuts import render

# Create your views here.
def index(request):

    return render(request,'frontend/index.html',{'type':'index'})


def Movie(request):
    return render(request,'frontend/index.html',{'type':'movie'})

def Sport(request):
    return render(request,'frontend/index.html',{'type':'sport'})

def Politics(request):
    return render(request,'frontend/index.html',{'type':'politics'})