from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL

def home(request):
    if request.method == "POST":
        long_url = request.POST.get("long_url")
        obj = ShortURL(long_url=long_url)
        obj.save()
        return render(request, "home.html", {"short_code": obj.short_code})
    return render(request, "home.html")

def redirect_view(request, code):
    obj = get_object_or_404(ShortURL, short_code=code)
    return redirect(obj.long_url)

# def home(request):
#     if request.method == "POST":
#         long_url = request.POST.get("long_url")
#         obj = ShortURL(long_url=long_url)
#         obj.save()  # generates short_code automatically
#         return render(request, "home.html", {"short_code": obj.short_code})
#     return render(request, "home.html")
