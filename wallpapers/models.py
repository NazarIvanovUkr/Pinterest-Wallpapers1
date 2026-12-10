from django.db import models
from django.conf import settings


class Wallpaper(models.Model):

    class Category(models.TextChoices):
        GAMING = 'gaming', 'Gaming'
        TECHNOLOGY = 'tech', 'Technology'
        MEMES = 'memes', 'Memes'
        NATURE = 'nature', 'Nature'
        ANIME = 'anime', 'Anime'
        ABSTRACT = 'abstract', 'Abstract'
        CARS = 'cars', 'Cars'
        SPACE = 'space', 'Space'
        MINIMAL = 'minimal', 'Minimal'
        OTHER = 'other', 'Other'

    class DeviceType(models.TextChoices):
        PC = 'pc', 'PC'
        MOBILE = 'mobile', 'Mobile'
        TABLET = 'tablet', 'Tablet'
        DUAL = 'dual', 'Dual Monitor'

    title = models.CharField(max_length=150, verbose_name='Назва')

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_wallpapers',
        verbose_name='Автор'
    )

    image = models.ImageField(
        upload_to='wallpapers/',
        verbose_name='Зображення'
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
        verbose_name='Категорія'
    )

    device_type = models.CharField(
        max_length=20,
        choices=DeviceType.choices,
        default=DeviceType.PC,
        verbose_name='Тип пристрою'
    )

    resolution = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='Роздільна здатність'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Опис'
    )

    downloads = models.PositiveIntegerField(
        default=0,
        verbose_name='Кількість завантажень'
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name='Рекомендовані'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата створення'
    )

    class Meta:
        verbose_name = 'Шпалери'
        verbose_name_plural = 'Шпалери'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Like(models.Model):
    wallpaper = models.ForeignKey(
        Wallpaper,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='wallpaper_likes'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['wallpaper', 'user'],
                name='unique_wallpaper_like'
            )
        ]

    def __str__(self):
        return f'{self.user} — {self.wallpaper}'


class Comment(models.Model):
    wallpaper = models.ForeignKey(
        Wallpaper,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='wallpaper_comments'
    )

    text = models.TextField(max_length=1000)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Комментарий от {self.user}'
