from django import forms
from .models import Wallpaper


class WallpaperCreateForm(forms.ModelForm):

    width = forms.IntegerField(
        label="Ширина (px)",
        min_value=1,
        max_value=30000,
        widget=forms.NumberInput(attrs={
            "class": "create-input",
            "id": "id_width",
            "placeholder": "Например: 1920",
        })
    )

    height = forms.IntegerField(
        label="Высота (px)",
        min_value=1,
        max_value=30000,
        widget=forms.NumberInput(attrs={
            "class": "create-input",
            "id": "id_height",
            "placeholder": "Например: 1080",
        })
    )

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

    def save(self, commit=True):
        wallpaper = super().save(commit=False)

        width = self.cleaned_data["width"]
        height = self.cleaned_data["height"]

        wallpaper.resolution = f"{width}x{height}"

        if commit:
            wallpaper.save()
            self.save_m2m()

        return wallpaper