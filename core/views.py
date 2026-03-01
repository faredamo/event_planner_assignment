from django.http import HttpResponse

def home_view(request):
    return HttpResponse("Welcome to home page")

def about_view(request):
    return HttpResponse("Welcome to about page")