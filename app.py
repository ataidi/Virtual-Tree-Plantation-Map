import leafmap.foliumap as leafmap
import random

# Créer la carte
m = leafmap.Map(center=[23.5, 78.9], zoom=5)

# Fond satellite
m.add_basemap("Esri.worldimagery")

# Ajouter 100 arbres
for i in range(100):
    lat = random.uniform(20, 30)
    lon = random.uniform(72, 88)

    m.add_marker(
        location=[lat, lon],
        popup="🌳 Tree Planted"
    )

# Sauvegarder en HTML
m.to_html("virtual_tree_map.html")

print("Carte créée avec succès !")