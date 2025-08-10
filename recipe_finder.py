import requests  # to get data from API

def find_recipes(ingredients):
    # Step 1: Prepare the ingredients for API
    ingredients_query = ",".join(ingredient.strip() for ingredient in ingredients.split(","))

    # Step 2: Call the API to search recipes
    url = f"https://www.themealdb.com/api/json/v1/1/filter.php?i={ingredients_query}"
    response = requests.get(url)

    if response.status_code != 200:
        print("❌ Error: Could not fetch recipes.")
        return

    data = response.json()
    meals = data.get("meals")

    if not meals:
        print("😔 No recipes found for those ingredients.")
        return

    # Step 3: Show list of recipes
    print(f"\n✅ Recipes you can make with: {ingredients_query}\n")
    for meal in meals[:5]:  # show top 5
        print(f"- {meal['strMeal']}")

    # Step 4: Get details for the first recipe
    first_meal_id = meals[0]['idMeal']
    details_url = f"https://www.themealdb.com/api/json/v1/1/lookup.php?i={first_meal_id}"
    details_data = requests.get(details_url).json()
    recipe = details_data['meals'][0]

    print(f"\n📌 Example Recipe: {recipe['strMeal']}")
    print(f"Category: {recipe['strCategory']}")
    print(f"Instructions: {recipe['strInstructions'][:300]}...")  # first 300 characters
    print(f"Link: {recipe['strSource'] or 'No link available'}")


# --- Program Start ---
ingredients = input("Enter the ingredients you have (comma separated): ")
find_recipes(ingredients)
