from django.shortcuts import render

# Create your views here.


def home(request):
    # return render(request, 'neticApp/home.html')
    if request.method == "GET":
        return render(request, 'neticApp/home.html')


def about(request):
    if request.method == "GET":
        return render(request, 'neticApp/about.html')