"""
Personal Recipe Gallery

Course: CST 205-01_2264
Authors: Erin Peca, Ethan Huang, Ivan Martinez,
Mohammed Nasr, and Von Llacuna
Date: December 11 2026

This Flask application searches TheMealDB API and displays
recipe photographs, ingredients, categories, and instructions.

Source for recipe data and photographs: https://www.themealdb.com/
"""

import json
import random
import re

import requests
from flask import Flask, Response, redirect, render_template, request, url_for


url = "https://themealdb.com/api/json/v1/1/filter.php?i=chicken_breast"
list_of_recipes = []

#API request to get the list of recipes with chicken breast as the main ingredient
#Created by Ethan Huang
params = {
    "strMeal": "",
    "strMealThumb": "",
    "idMeal": ""
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    list_of_recipes = data.get("meals") or []  # Extract the list of recipes from the response

    # Process the data as needed
    #print(json.dumps(data, indent=4))
except (requests.RequestException, ValueError) as e:
    print(f"Error fetching data: {e}")


def get_recipe_id(recipe_name):
    for recipe in list_of_recipes:
        if recipe["strMeal"].lower() == recipe_name.lower():
            return recipe["idMeal"]
    return None


#This is for testing
recipe_id_test = get_recipe_id("Belgian Waterzooi Chicken")
recipe_url = f"https://themealdb.com/api/json/v1/1/lookup.php?i={recipe_id_test}"

# Only request details if the first search found the test recipe.
if recipe_id_test is not None:
    try:
        response = requests.get(recipe_url, timeout=10)
        response.raise_for_status()
        recipe_data = response.json()

        # Process the recipe data as needed
        # print(json.dumps(recipe_data, indent=4))
    except (requests.RequestException, ValueError) as e:
        print(f"Error fetching recipe details: {e}")


app = Flask(__name__)


# Category choices and the function that shares them with the templates.
#Made by Mohammed Nasr
CATEGORIES = ["Breakfast", "Chicken", "Pasta", "Seafood", "Vegetarian", "Dessert"]


@app.context_processor
def share_categories():
    """Make the category list available to the HTML templates."""
    return {"categories": CATEGORIES}


#Home page route that displays the search form and handles the form submission
#Made by Ethan Huang
# route decorator binds a function to a URL
@app.route('/', methods=['GET', 'POST'])
def home():
    main_ingredient = ""

    if request.method == 'POST':
        # Search validation and the recipe-name search option.
        #Made by Mohammed Nasr
        main_ingredient = request.form.get('main_ingredient', '').strip()

        if not main_ingredient:
            return render_template(
                "home.html",
                main_ingredient="",
                error="Enter an ingredient or a recipe name to search."
            ), 400

        # The original form searches by ingredient. The updated form
        # also lets the visitor choose a recipe-name search.
        if request.form.get("search_type") == "name":
            return redirect(url_for("name_gallery", name=main_ingredient))

        return redirect(url_for('ingredient_gallery', ingredient=main_ingredient))

    return render_template("home.html", main_ingredient=main_ingredient)


#Route for displaying the recipe gallery based on the main ingredient
#Made by Von Andre Llacuna
@app.route('/ingredientGallery/<ingredient>')
def ingredient_gallery(ingredient):
    ingredient = ingredient.replace("-", " ").strip()

    url = "https://themealdb.com/api/json/v1/1/filter.php"

    # Timeout and error handling for the existing ingredient search.
    #Made by Mohammed Nasr
    try:
        response = requests.get(url, params={"i": ingredient}, timeout=10)
        response.raise_for_status()
        data = response.json()
        recipes = data.get("meals") or []
    except (requests.RequestException, ValueError):
        return render_template(
            "gallery.html",
            ingredient=ingredient,
            recipes=[],
            error="The recipe service is unavailable. Please try again."
        ), 502

    return render_template(
        "gallery.html",
        recipes=recipes,
        ingredient=ingredient,
        title=f"Recipes with {ingredient}"
    )


#Route for displaying the details of a specific recipe based on its ID
#Made by Ivan Martinez
@app.route('/recipe/<recipe_id>')
def recipe_details(recipe_id):
    """Display the full details for one recipe from TheMealDB."""
    url = "https://themealdb.com/api/json/v1/1/lookup.php"

    try:
        response = requests.get(url, params={"i": recipe_id}, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return render_template(
            "recipe.html",
            recipe=None,
            error="We could not load this recipe right now. Please try again."
        ), 502

    meals = data.get("meals") or []

    # Added the list check because TheMealDB can return the text "Invalid ID".
    #Made by Mohammed Nasr
    if not isinstance(meals, list) or not meals:
        return render_template(
            "recipe.html",
            recipe=None,
            error="That recipe could not be found."
        ), 404

    return render_template("recipe.html", recipe=meals[0], error=None)


# Shared results for recipe-name searches and category browsing.
#Made by Mohammed Nasr
def show_search_results(endpoint, parameters, heading):
    """Use the existing gallery template for name and category searches."""
    url = f"https://themealdb.com/api/json/v1/1/{endpoint}"

    try:
        response = requests.get(url, params=parameters, timeout=10)
        response.raise_for_status()
        data = response.json()
        recipes = data.get("meals") or []
    except (requests.RequestException, ValueError) as error:
        app.logger.warning("Recipe search failed for %s: %s", parameters, error)
        return render_template(
            "gallery.html",
            title=heading,
            recipes=[],
            error="The recipe service is unavailable. Please try again."
        ), 502

    return render_template(
        "gallery.html",
        title=heading,
        recipes=recipes
    )


# Route for searching for a recipe by name.
#Made by Mohammed Nasr
@app.route("/search/name")
def name_gallery():
    """Find recipes by name, such as 'carbonara'."""
    name = request.args.get("name", "").strip()

    if not name:
        return redirect(url_for("home"))

    return show_search_results(
        "search.php",
        {"s": name},
        f'Recipes matching “{name}”'
    )


# Route for browsing recipes in a selected category.
#Made by Mohammed Nasr
@app.route("/category/<category>")
def category_gallery(category):
    """Show recipes from a category selected on the home page."""
    if category not in CATEGORIES:
        return render_template(
            "gallery.html",
            title="Category unavailable",
            recipes=[],
            error="Choose a category from the home page."
        ), 404

    return show_search_results(
        "filter.php",
        {"c": category},
        f"{category} recipes"
    )


# Photo fallback used by the gallery and recipe-details templates.
#Made by Mohammed Nasr
@app.route("/meal-photo/<filename>")
def meal_photo(filename):
    """Retry a TheMealDB photo through Flask if the browser cannot load it."""

    # Accept a single image filename from TheMealDB's meal-photo folder.
    image_pattern = r"[A-Za-z0-9_-]+\.(jpg|jpeg|png|webp)"
    if not re.fullmatch(image_pattern, filename, re.IGNORECASE):
        return "", 404

    image_url = f"https://themealdb.com/images/media/meals/{filename}"

    try:
        response = requests.get(image_url, timeout=6, allow_redirects=False)
        image_type = response.headers.get("Content-Type", "").split(";")[0]

        if response.status_code != 200:
            return "", 404

        if image_type not in {"image/jpeg", "image/png", "image/webp"}:
            return "", 404

        # Let the browser reuse a successful photo for the rest of the day.
        return Response(
            response.content,
            mimetype=image_type,
            headers={"Cache-Control": "public, max-age=86400"}
        )

    except requests.RequestException:
        return "", 502