from django.shortcuts import render
from.models import Events
# Create your views here.

def event_form(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        location = request.POST['location']
        date = request.POST['date']
        time = request.POST['time']
        image=request.FILES.get("image")
        event_info =Events(username=username, email=email, password=password, location=location, date=date, time=time)
        event_info.save()
    return render(request, "index.html")