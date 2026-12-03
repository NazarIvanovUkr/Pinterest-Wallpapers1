from django import forms
from .models import Wallpaper


class WallpaperCreateForm(forms.ModelForm):
    class Meta:
        model = Wallpaper
        fields = [
            "title",
            "image",
            "category",
            "device_type",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "create-input",
                "placeholder": "Например: Dark Gaming Setup",
            }),
            "image": forms.ClearableFileInput(attrs={
                "class": "create-input create-file",
                "accept": "image/*",
                "id": "id_image",
            }),
            "category": forms.Select(attrs={
                "class": "create-input",
            }),
            "device_type": forms.Select(attrs={
                "class": "create-input",
            }),
        }

    def clean_image(self):
        image = self.cleaned_data.get("image")

        if image and image.size > 10 * 1024 * 1024:
            raise forms.ValidationError(
                "Размер изображения не должен превышать 10 МБ."
            )

        return image
