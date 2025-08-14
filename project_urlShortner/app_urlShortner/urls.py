from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),  # homepage
    path("<str:code>/", views.redirect_view, name="redirect"),  # redirect short code
]
