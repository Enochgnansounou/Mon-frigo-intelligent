# 1. Notre mini base de données de recettes
RECETTES = {
    "Riz au gras": ["riz", "tomate", "oignon", "huile"],
    "Omelette simple": ["oeuf", "sel", "poivre", "beurre"],
    "Salade fraiche": ["tomate", "concombre", "oignon", "huile"],
}

# 2. Ce que l'utilisateur a dans son frigo
frigo_utilisateur = ["riz", "tomate", "oignon", "piment",]

# 2. La logique d'association des recettes avec les ingrédients disponibles
recettes_possibles = []
for nom_recette, ingredients_requis in RECETTES.items():
    #On vérifie si tous les ingrédients requis pour la recette sont présents dans le frigo de l'utilisateur
    peut_cuisiner = all(ingredient in frigo_utilisateur for ingredient in ingredients_requis)

    if peut_cuisiner:
        recettes_possibles.append(nom_recette)

# 4. Affichage du resultat
print("Avec votre frigo, vous pouvez cuisiner :", recettes_possibles)