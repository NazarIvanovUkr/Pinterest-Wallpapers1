from django.urls import path
from . import views

app_name = "wallpapers"

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_wallpaper, name="create_wallpaper"),
    path("<int:pk>/", views.wallpaper_detail, name="wallpaper_detail"),
]