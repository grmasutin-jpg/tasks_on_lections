from django.shortcuts import render

import requests
from django.shortcuts import render


def get_breeds():
    """Возвращает список пород собак."""
    response = requests.get(
        "https://dog.ceo/api/breeds/list/all",
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    return list(data["message"].keys())


def get_dog_image(breed):
    """Возвращает ссылку на фотографию собаки."""
    response = requests.get(
        f"https://dog.ceo/api/breed/{breed}/images/random",
        timeout=10,
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()
    return response.json()["message"]


def dogs_view(request):
    """Отображает список пород и фотографии собак."""
    breeds = []
    images = []
    errors = []

    try:
        breeds = get_breeds()
        user_input = request.GET.get("breeds", "")

        if user_input:
            selected_breeds = user_input.split(",")

            for breed in selected_breeds:
                breed = breed.strip().lower()

                if breed not in breeds:
                    errors.append(f"Порода {breed} не найдена.")
                    continue

                image = get_dog_image(breed)

                if image:
                    images.append({
                        "breed": breed,
                        "url": image,
                    })
                else:
                    errors.append(f"Фото породы {breed} не найдено.")

    except requests.RequestException:
        errors.append("Не удалось получить данные от Dog API.")

    context = {
        "breeds": breeds,
        "images": images,
        "errors": errors,
    }

    return render(request, "dogs/dogs.html", context)