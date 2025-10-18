from django.shortcuts import render

# Create your views here.

def loh(request):
    return render(request, 'geeks.html')