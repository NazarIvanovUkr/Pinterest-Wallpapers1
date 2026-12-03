from django.shortcuts import render, get_object_or_404
from .models import Wallpaper
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import WallpaperCreateForm


@login_required(login_url="accounts:login")
def create_wallpaper(request):
    if request.method == "POST":
        form = WallpaperCreateForm(request.POST, request.FILES)

        if form.is_valid():
            wallpaper = form.save(commit=False)
            wallpaper.save()
            return redirect("wallpapers:home")
    else:
        form = WallpaperCreateForm()

    return render(request, "Wallpaper_creater.html", {
        "form": form
    })

def home(request):
    wallpapers = Wallpaper.objects.all()

    search_query = request.GET.get('q','').strip()
    category = request.GET.get('category','').strip()

    if search_query:
        wallpapers = wallpapers.filter(
            title__icontains=search_query
        )

    if category:
        wallpapers = wallpapers.filter(
            category=category
        )

    categories = Wallpaper.Category.choices

    context = {
        'wallpapers': wallpapers,
        'categories': categories,
        'search_query': search_query,
        'search_category': category,
        'total_wallpapers': Wallpaper.objects.count(),
    }

    return render(request, 'home.html', context)

def wallpaper_detail(request, pk):
    wallpaper = get_object_or_404(Wallpaper, pk=pk)

    return render(request, "wallpaper_detail.html", {
        "wallpaper": wallpaper
    })

    context = {
        'wallpaper': wallpaper,
        'related_wallpapers': related_wallpapers,
    }

    return render(
        request,
        'wallpaper_detail.html',
        context
    )