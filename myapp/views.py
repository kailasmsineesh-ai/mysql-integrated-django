from django.shortcuts import render
from .models import Empdetails

# Create your views here.

def home(request):
    data = Empdetails.objects.all()
    return render(request, 'home.html',{'datas':data})