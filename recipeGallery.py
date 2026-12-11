import requests
import json
from flask import Flask, render_template, request, redirect, url_for

"""
Course: CST205-01_2264: Multimedia Design & Progmng 
Created by: Von Andre Llacuna, Ethan Huang, Mohammed Nasr, Ivan Martinez
12/11/2026

"""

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
    response = requests.get(url, params=params)
    response.raise_for_status()  
    data = response.json()
    list_of_recipes = data.get("meals", [])  # Extract the list of recipes from the response
    
    # Process the data as needed
    #print(json.dumps(data, indent=4))  
except requests.RequestException as e:
    print(f"Error fetching data: {e}")

def get_recipe_id(recipe_name):
    for recipe in list_of_recipes:
        if recipe["strMeal"].lower() == recipe_name.lower():
            return recipe["idMeal"]
    return None

#This is for testing
recipe_id_test = get_recipe_id("Belgian Waterzooi Chicken")
recipe_url = f"https://themealdb.com/api/json/v1/1/lookup.php?i={recipe_id_test}"

try:
    response = requests.get(recipe_url)
    response.raise_for_status()  
    recipe_data = response.json()
    
    # Process the recipe data as needed
    # print(json.dumps(recipe_data, indent=4))
except requests.RequestException as e:
    print(f"Error fetching recipe details: {e}")

    
app = Flask(__name__)



#Home page route that displays the search form and handles the form submission
#Made by Ethan Huang
# route decorator binds a function to a URL
@app.route('/', methods=['GET', 'POST'])
def home():
    main_ingredient = ""
    if request.method == 'POST':
        main_ingredient = request.form.get('main_ingredient')
        return redirect(url_for('ingredient_gallery', ingredient=main_ingredient))
        
    return render_template("home.html", main_ingredient=main_ingredient)

#Route for displaying the recipe gallery based on the main ingredient
#Made by Von Andre Llacuna

@app.route('/ingredientGallery/<ingredient>')
def ingredient_gallery(ingredient):
    ingredient = ingredient.replace("-", " ")

    url = "https://themealdb.com/api/json/v1/1/filter.php"
    response = requests.get(url, params={"i": ingredient})

    data = response.json()
    recipes = data.get("meals", [])

    return render_template(
        "gallery.html", 
        recipes=recipes,
        ingredient=ingredient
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
    except requests.RequestException:
        return render_template(
            "recipe.html",
            recipe=None,
            error="We could not load this recipe right now. Please try again."
        ), 502

    meals = data.get("meals") or []
    if not meals:
        return render_template(
            "recipe.html",
            recipe=None,
            error="That recipe could not be found."
        ), 404

    return render_template("recipe.html", recipe=meals[0], error=None)