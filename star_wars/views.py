import requests
from django.views.generic import TemplateView

SWAPI_BASE_URL = "https://swapi.dev/api"


class SwapiListView(TemplateView):
    template_name = "star_wars/list.html"
    endpoint = ""
    title = ""
    detail_url_name = ""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page = self.request.GET.get('page', 1)

        try:
            response = requests.get(f"{SWAPI_BASE_URL}/{self.endpoint}/?page={page}", timeout=10)
            if response.status_code == 200:
                data = response.json()
                items = data.get('results', [])

                for item in items:
                    item['id'] = item['url'].strip('/').split('/')[-1]

                context['items'] = items
                context['title'] = self.title
                context['detail_url_name'] = self.detail_url_name

                if data.get('next'):
                    context['next_page'] = int(page) + 1
                if data.get('previous'):
                    context['prev_page'] = int(page) - 1
        except requests.RequestException:
            context['error'] = "Помилка з'єднання з API SWAPI."

        return context


class SwapiDetailView(TemplateView):
    endpoint = ""
    context_object_name = "item"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item_id = self.kwargs.get('id')

        try:
            response = requests.get(f"{SWAPI_BASE_URL}/{self.endpoint}/{item_id}/", timeout=10)
            if response.status_code == 200:
                context[self.context_object_name] = response.json()
            else:
                context['error'] = "Об'єкт не знайдено."
        except requests.RequestException:
            context['error'] = "Помилка з'єднання з API SWAPI."

        return context


class HomeView(TemplateView):
    template_name = "star_wars/home.html"


class FilmListView(SwapiListView):
    endpoint = "films"
    title = "Фільми серії"
    detail_url_name = "film_detail"


class FilmDetailView(SwapiDetailView):
    endpoint = "films"
    context_object_name = "film"
    template_name = "star_wars/film_detail.html"


class CharacterListView(SwapiListView):
    endpoint = "people"
    title = "Головні Герої"
    detail_url_name = "character_detail"


class CharacterDetailView(SwapiDetailView):
    endpoint = "people"
    context_object_name = "character"
    template_name = "star_wars/character_detail.html"


class PlanetListView(SwapiListView):
    endpoint = "planets"
    title = "Планети"
    detail_url_name = "planet_detail"


class PlanetDetailView(SwapiDetailView):
    endpoint = "planets"
    context_object_name = "planet"
    template_name = "star_wars/planet_detail.html"


class StarshipListView(SwapiListView):
    endpoint = "starships"
    title = "Космічні Кораблі"
    detail_url_name = "starship_detail"


class StarshipDetailView(SwapiDetailView):
    endpoint = "starships"
    context_object_name = "starship"
    template_name = "star_wars/starship_detail.html"