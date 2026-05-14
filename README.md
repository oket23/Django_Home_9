# Django Star Wars API Explorer (SWAPI)

A Django project demonstrating the integration of an external RESTful API into a web application. This project consumes data from the Star Wars API (`https://swapi.dev/`) to dynamically render information about the Star Wars universe without storing data locally.

## Problem Statement
The goal of this project is to build an interactive encyclopedia using an external API. It fulfills the following requirements:
1. **Films:** Fetch and display all Star Wars films. Clicking on a specific film reveals detailed information (director, release date, opening crawl).
2. **Characters:** Fetch and display the main characters. Clicking on a character reveals attributes like height, mass, gender, and birth year.
3. **Planets:** Fetch and display a list of planets. Clicking on a planet provides details about its climate, terrain, population, and gravity.
4. **Starships:** Fetch and display various starships. Detailed views include manufacturer, cost in credits, crew, and hyperdrive rating.

## Technology Stack
- **Backend:** Python 3.12+, Django 5.0+
- **External Dependencies:** `requests` library for HTTP API calls
- **Frontend:** HTML5 with Bootstrap 5 for responsive layout and styling
- **Database:** None (Data is fetched strictly "on-the-fly" via external API)
- **Logic:** Class-Based Views (CBV), TemplateViews

## Architecture Overview
The application is built within a dedicated `star_wars` app, showcasing a highly scalable approach to third-party API integration:
1. **Generic API Views (`views.py`)**: To adhere to the DRY (Don't Repeat Yourself) principle, core API fetching logic is encapsulated in base classes (`SwapiListView` and `SwapiDetailView`). These classes handle timeouts, JSON parsing, URL manipulation (extracting IDs from API endpoints), and robust pagination logic.
2. **Dynamic Routing (`urls.py`)**: URL parameters (`<int:id>`) are seamlessly passed to the detail views to query the specific SWAPI endpoints.
3. **Universal Templates**: Reusable templates (like `list.html`) drastically reduce HTML duplication, handling varying API data structures elegantly using Django template filters (`{{ item.title|default:item.name }}`).

## Project Structure
```text
.
├── star_wars/            # Core application
│   ├── urls.py           # App-level routing for lists and detail views
│   ├── views.py          # Class-Based Views fetching data via requests
│   └── templates/        # App specific templates
│       └── star_wars/        
│           ├── home.html               # Main dashboard with module links
│           ├── list.html               # Universal paginated listing UI
│           ├── film_detail.html        # Specific UI for films
│           ├── character_detail.html   # Specific UI for characters
│           ├── planet_detail.html      # Specific UI for planets
│           └── starship_detail.html    # Specific UI for starships
├── config/               # System-wide configuration (project root)
│   ├── settings.py       # App registration
│   └── urls.py           # Root routing mapping to star_wars.urls
└── manage.py             # Django management script
```

## How to Run Locally

1. Clone the repository or navigate to the project folder.
2. Create and activate a virtual environment (optional but highly recommended):
```bash
python -m venv .venv
# For Windows:
.venv\Scripts\activate
# For macOS/Linux:
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install django requests
```

4. Start the development server (no database migrations are required as models are not used):
```bash
python manage.py runserver
```

5. Open your browser to explore the features:
* **Main Menu:** `http://127.0.0.1:8000/`
* Use the interface to navigate between Films, Characters, Planets, and Starships.
