# Personal Recipe Gallery
Course: CST 205-01 — Multimedia Programming  
Team members: Erin Peca, Ethan Huang, Ivan Martinez, Mohammed Nasr, and Von Llacuna  
Project date: December 11, 2026  
Submission due: December 16, 2026  
GitHub repository: https://github.com/IvanssM/PersonalRecipeGallery

## About the Project
Personal Recipe Gallery helps home cooks decide what to make. Enter an ingredient you have, search for a dish by name, or browse a recipe category. Select a recipe card to see a photograph of the finished dish, ingredient measurements, and cooking instructions.

## Features
- Search by ingredient, such as `spaghetti`.
- Search by recipe name, such as `carbonara`.
- Browse Breakfast, Chicken, Pasta, Seafood, Vegetarian, and Dessert recipes.
- View food photographs, ingredients, instructions, and available cuisine information.
- Retry a failed photo request through Flask and display a message if the photo is unavailable.
- Use the gallery on desktop and mobile screens.

## Requirements
Install Python 3 with pip. The application needs an internet connection to retrieve recipes and photographs from TheMealDB.

The `requirements.txt` file lists both third-party packages:

| Package | Purpose |
| --- | --- |
| Flask | Runs the web application, handles routes and forms, and renders the HTML templates using Jinja. |
| requests | Retrieves recipe data and photographs from TheMealDB. |

Flask installs Jinja automatically. The `json`, `random`, and `re` modules come with Python.

## Installation
Clone the repository and open the project folder. If you downloaded the project as a ZIP, extract it and open a terminal in the folder containing `recipeGallery.py` and `requirements.txt`.

```bash
git clone https://github.com/IvanssM/PersonalRecipeGallery.git
cd PersonalRecipeGallery
```

Create and activate a virtual environment using the commands for your operating system.

Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

With the virtual environment active, install all project dependencies with one command:

```bash
python -m pip install -r requirements.txt
```

## Run the Application
From the project folder, run:

```bash
python -m flask --app recipeGallery run --debug
```

Open **http://127.0.0.1:5000/** in your browser. Keep the terminal open while using the application. Press `Ctrl+C` in the terminal to stop the server.

## Project Structure
```text
PersonalRecipeGallery/
├── recipeGallery.py          # Flask routes and TheMealDB requests
├── requirements.txt          # Python packages installed by pip
├── README.md
├── .gitignore
├── templates/
│   ├── home.html             # Search form and category links
│   ├── gallery.html          # Recipe search results
│   ├── recipe.html           # Ingredients and cooking instructions
│   └── _meal_photo.html      # Shared photo display and retry behavior
└── static/
    └── css/
        └── styles.css        # Shared styling and responsive layouts
```

## Quick Test
| Action | Expected result |
| --- | --- |
| Select **Ingredient**, enter `spaghetti`, and click **Find recipes**. | A gallery displays matching recipes and their photos. |
| Select **Recipe name** and search for `carbonara`. | The gallery displays recipes whose names match the search. |
| Click **Breakfast**, then open a recipe card. | The detail page displays the dish, its ingredients, and its instructions. |
| Search for `zzzzzz`. | The gallery displays “No recipes found.” |

## Data and Photo Credits
Recipe names, ingredient measurements, instructions, categories, and food photographs are provided by [TheMealDB](https://www.themealdb.com/). The application uses its ingredient and category filters, recipe-name search, and recipe-ID lookup. See the [TheMealDB API documentation](https://www.themealdb.com/api.php).

## Future Work
Add a recipe-submission form and save submitted recipes in SQLite so they remain available after the application restarts. Include those recipes in search results alongside recipes from TheMealDB.