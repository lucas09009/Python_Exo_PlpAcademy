# Étape 1 : Créer une liste vide
my_list = []

# Étape 2 : Ajouter les éléments
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Étape 3 : Insérer 15 à l'indice 2
my_list.insert(2, 15)

# Étape 4 : Étendre avec une autre liste
my_list.extend([50, 60, 70])

# Étape 5 : Supprimer le dernier élément
my_list.pop()

# Étape 6 : Trier la liste
my_list.sort()

# Étape 7 : Trouver et afficher l'index de la valeur 30
index_de_30 = my_list.index(30)
print(index_de_30)

# Afficher la liste finale
print(my_list)
