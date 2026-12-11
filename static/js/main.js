
document.addEventListener('DOMContentLoaded', () => {

    // MOBILE MENU

    const menuButton = document.getElementById('mobileMenuButton');
    const navLinks = document.querySelector('.nav-links');

    if (menuButton && navLinks) {
        menuButton.addEventListener('click', () => {
            const isOpen = navLinks.classList.toggle('mobile-open');

            menuButton.setAttribute('aria-expanded', String(isOpen));
            menuButton.textContent = isOpen ? '✕' : '☰';
        });
    }


    // FAVORITES

    const getFavorites = () => {
        try {
            return JSON.parse(
                localStorage.getItem('wallpaperFavorites') || '[]'
            );
        } catch {
            return [];
        }
    };

    const saveFavorites = (favorites) => {
        localStorage.setItem(
            'wallpaperFavorites',
            JSON.stringify(favorites)
        );
    };

    const favoriteButtons = document.querySelectorAll(
        '[data-favorite]'
    );

    favoriteButtons.forEach(button => {
        const wallpaperId = Number(button.dataset.favorite);

        const updateButton = () => {
            const isFavorite = getFavorites().includes(wallpaperId);

            button.classList.toggle('is-favorite', isFavorite);
            button.textContent = isFavorite ? '♥' : '♡';
            button.setAttribute('aria-pressed', String(isFavorite));
            button.setAttribute(
                'aria-label',
                isFavorite ? 'Remove from favorites' : 'Add to favorites'
            );
        };

        updateButton();

        button.addEventListener('click', (event) => {
            event.preventDefault();
            event.stopPropagation();

            let favorites = getFavorites();

            if (favorites.includes(wallpaperId)) {
                favorites = favorites.filter(
                    id => id !== wallpaperId
                );
            } else {
                favorites.push(wallpaperId);
            }

            saveFavorites(favorites);
            updateButton();
        });
    });

});

        // WALLPAPER RESOLUTION DETECTION

    const imageInput = document.getElementById('id_image');
    const previewImage = document.getElementById('previewImage');
    const uploadPlaceholder = document.getElementById('uploadPlaceholder');
    const resolutionInfo = document.getElementById('resolutionInfo');

    const widthInput = document.getElementById('id_width');
    const heightInput = document.getElementById('id_height');

    if (imageInput) {
        imageInput.addEventListener('change', function () {
            const file = this.files[0];

            if (!file) return;

            if (!file.type.startsWith('image/')) {
                if (resolutionInfo) {
                    resolutionInfo.textContent = 'Выберите изображение.';
                }
                return;
            }

            const imageUrl = URL.createObjectURL(file);
            const image = new Image();

            image.onload = function () {
                const width = image.naturalWidth;
                const height = image.naturalHeight;

                if (widthInput) {
                    widthInput.value = width;
                }

                if (heightInput) {
                    heightInput.value = height;
                }

                if (resolutionInfo) {
                    resolutionInfo.innerHTML =
                        `Определено автоматически: <strong>${width} × ${height} px</strong>`;
                }

                if (previewImage) {
                    previewImage.src = imageUrl;
                    previewImage.style.display = 'block';
                }

                if (uploadPlaceholder) {
                    uploadPlaceholder.style.display = 'none';
                }

                URL.revokeObjectURL(imageUrl);
            };

            image.onerror = function () {
                URL.revokeObjectURL(imageUrl);

                if (resolutionInfo) {
                    resolutionInfo.textContent =
                        'Не удалось определить разрешение.';
                }
            };

            image.src = imageUrl;
        });
    }