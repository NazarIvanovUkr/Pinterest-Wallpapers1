
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Wallpaper, Like, Comment
from .forms import WallpaperCreateForm


@login_required(login_url="accounts:login")
def create_wallpaper(request):
    if request.method == "POST":
        form = WallpaperCreateForm(request.POST, request.FILES)

        if form.is_valid():
            wallpaper = form.save(commit=False)
            wallpaper.created_by = request.user
            wallpaper.save()

            return redirect("wallpapers:home")
    else:
        form = WallpaperCreateForm()

    return render(request, "Wallpaper_creater.html", {"form": form})

def home(request):
    wallpapers = Wallpaper.objects.all()

    search_query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    if search_query:
        wallpapers = wallpapers.filter(
            title__icontains=search_query
        )

    if category:
        wallpapers = wallpapers.filter(category=category)

    context = {
        'wallpapers': wallpapers,
        'categories': Wallpaper.Category.choices,
        'search_query': search_query,
        'search_category': category,
        'total_wallpapers': Wallpaper.objects.count(),
    }

    return render(request, 'home.html', context)


def wallpaper_detail(request, pk):
    wallpaper = get_object_or_404(Wallpaper, pk=pk)

    related_wallpapers = Wallpaper.objects.filter(
        category=wallpaper.category
    ).exclude(pk=wallpaper.pk)[:8]

    comments = wallpaper.comments.select_related('user').all()

    liked_by_user = False

    if request.user.is_authenticated:
        liked_by_user = Like.objects.filter(
            wallpaper=wallpaper,
            user=request.user
        ).exists()

    context = {
        'wallpaper': wallpaper,
        'related_wallpapers': related_wallpapers,
        'comments': comments,
        'likes_count': wallpaper.likes.count(),
        'liked_by_user': liked_by_user,
    }

    return render(request, 'wallpaper_detail.html', context)


@login_required(login_url="accounts:login")
@require_POST
def toggle_like(request, pk):
    wallpaper = get_object_or_404(Wallpaper, pk=pk)

    like = Like.objects.filter(
        wallpaper=wallpaper,
        user=request.user
    )

    if like.exists():
        like.delete()
    else:
        Like.objects.create(
            wallpaper=wallpaper,
            user=request.user
        )

    return redirect('wallpapers:wallpaper_detail', pk=pk)


@login_required(login_url="accounts:login")
@require_POST
def add_comment(request, pk):
    wallpaper = get_object_or_404(Wallpaper, pk=pk)

    text = request.POST.get('text', '').strip()

    if text:
        Comment.objects.create(
            wallpaper=wallpaper,
            user=request.user,
            text=text
        )

    return redirect('wallpapers:wallpaper_detail', pk=pk)


@login_required(login_url="accounts:login")
@require_POST
def delete_comment(request, pk, comment_id):
    comment = get_object_or_404(
        Comment,
        pk=comment_id,
        wallpaper_id=pk,
        user=request.user
    )

    comment.delete()

    return redirect('wallpapers:wallpaper_detail', pk=pk)

@login_required(login_url="accounts:login")
@require_POST
def delete_wallpaper(request, pk):
    wallpaper = get_object_or_404(
        Wallpaper,
        pk=pk,
        created_by=request.user
    )

    wallpaper.delete()

    return redirect("wallpapers:home")
