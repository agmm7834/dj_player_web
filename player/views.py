from django.shortcuts import render, redirect
from .models import Song

def index(request):
    if request.method == "POST":
        title = request.POST["title"]
        file = request.FILES["file"]
        Song.objects.create(title=title, file=file)
        return redirect("/")

    songs = Song.objects.all()
    return render(request, "index.html", {"songs": songs})

