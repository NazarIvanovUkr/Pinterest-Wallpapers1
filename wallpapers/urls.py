
from django.urls import path
from . import views

app_name = "wallpapers"

urlpatterns = [
    path("", views.home, name="home"),

    path("create/", views.create_wallpaper, name="create_wallpaper"),

    path("delete/<int:pk>/", views.delete_wallpaper, name="delete_wallpaper"),

    path("<int:pk>/", views.wallpaper_detail, name="wallpaper_detail"),

    path("<int:pk>/like/", views.toggle_like, name="toggle_like"),

    path("<int:pk>/comment/", views.add_comment, name="add_comment"),

    path(
        "<int:pk>/comment/<int:comment_id>/delete/",
        views.delete_comment,
        name="delete_comment"
    ),
]
