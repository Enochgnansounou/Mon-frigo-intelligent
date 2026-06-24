from flask import Flask, render_template, request
import g4f

app = Flask(__name__)

# Une liste de recettes simples et courantes
RECETTES_LOCALES = {
    "Riz au gras": ["rice", "tomato", "onion"],
    "Omelette aux tomates": ["egg", "tomato", "onion"],
    "Riz aux œufs sautés": ["rice", "egg", "onion"],
    "Pâtes au fromage et beurre": ["pasta", "cheese", "butter"],
    "Purée de pommes de terre": ["potato", "milk", "butter"],
    "Poulet sauté aux oignons": ["chicken", "onion", "garlic"],
    "Sandwich thon et fromage": ["bread", "tuna", "cheese"],
    "Gratin de pâtes au poulet": ["pasta", "chicken", "cheese"]
}

@app.route("/", methods=["GET", "POST"])
def index():
    recettes_possibles = []
    ingredients_cochés = []
    recette_ia = None

    if request.method == "POST":
        ingredients_cochés = request.form.getlist("ingredients")
        
        # OPTION 1 : Recettes locales simples (Bouton Vert)
        if "action_classique" in request.form:
            for nom_recette, ingredients_requis in RECETTES_LOCALES.items():
                # On vérifie si l'utilisateur a sélectionné TOUS les ingrédients requis pour ce plat
                if all(ingr in ingredients_cochés for ingr in ingredients_requis):
                    recettes_possibles.append(nom_recette)

        # OPTION 2 : L'IA donne la recette complète (Bouton Violet)
        if "action_ia" in request.form and ingredients_cochés:
            prompt = (
                f"Donne-moi une recette de cuisine ultra simple, rapide et familiale en français "
                f"en utilisant ces ingrédients : {', '.join(ingredients_cochés)}. "
                f"Donne un titre simple, la liste des ingrédients utilisés, et les étapes de préparation claires (Étape 1, Étape 2...)."
            )
            try:
                response = g4f.ChatCompletion.create(
                    model=g4f.models.gpt_4,
                    messages=[{"role": "user", "content": prompt}],
                )
                recette_ia = response
            except Exception:
                recette_ia = "L'IA a eu un petit coup de fatigue. Réessaie ou utilise le bouton vert !"

    return render_template("index.html", recettes=recettes_possibles, coches=ingredients_cochés, recette_ia=recette_ia)

if __name__ == "__main__":
    app.run(debug=True)