import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
from scipy import stats
# ============================================
# DONNÉES D'EXEMPLE
# ============================================
notes = [5.675,0.775,3.7,2.25,4.65,5.375,2.1,8.275,8.05,0.6,0.225,1.05,10.975,11.25,8.525,4.675,7.025,4,1.325,9.1,6.525,0.075,2.075,9.75,1.025,7.25,12.9,5.375,1.25,2.95,5.275,3.275,6.55,8,9.475,7.9,6.125,4.05,11.45,3.225,1.05,2.225,5.2,12.975,4.325,7.7,13.475,2.4,0,13.925,5.25,6.075,5.35,0.375,3,3.5,11.8,4.125,3.225,10.95,1.925,0,0,1.275,3.6,9.65,14.675]
note_max = 20
#Arroundi les notes au demi point
notes = [round(n*2)/2 for n in notes]
# ============================================
# CALCULS STATISTIQUES
# ============================================
moyenne = np.mean(notes)
mediane = np.median(notes)
ecart_type = np.std(notes)
note_min = min(notes)
note_maximale = max(notes)
effectif = len(notes)

# Comptage des notes
compteur = Counter(notes)
notes_uniques = sorted(compteur.keys())
frequences = [compteur[note] for note in notes_uniques]

# Répartition par tranches
tranches = {
    'Excellent (16-20)': len([n for n in notes if 16 <= n <= 20]),
    'Bien (12-15)': len([n for n in notes if 12 <= n < 16]),
    'OK (8-11)': len([n for n in notes if 8 <= n < 12]),
    'Echec Moyen (4-7)': len([n for n in notes if 4 <= n < 8]),
    'Echec Total(0-3)': len([n for n in notes if 0 <= n < 4]),
}

# ============================================
# CRÉATION DES GRAPHIQUES
# ============================================
fig = plt.figure(figsize=(16, 10))
fig.suptitle('Analyse Complète des Notes', fontsize=16, fontweight='bold')

# 0. Histogramme des notes
ax1 = plt.subplot(2, 3, 1)
ax1.bar(notes_uniques, frequences, color='steelblue', edgecolor='black', alpha=0.7,width=0.5)
x_gaussian = np.linspace(min(notes_uniques), max(notes_uniques), 200)
gaussian_curve = stats.norm.pdf(x_gaussian, moyenne, ecart_type)
# Mise à l'échelle pour correspondre aux fréquences
gaussian_scaled = gaussian_curve * (max(frequences) / max(gaussian_curve))
ax1.plot(x_gaussian, gaussian_scaled, 'r-', linewidth=2.5, label='Courbe gaussienne')

ax1.axvline(moyenne, color='red', linestyle='--', linewidth=2, alpha=0.7, label=f'Moyenne: {moyenne:.2f}')
ax1.axvline(mediane, color='green', linestyle='--', linewidth=2, alpha=0.7, label=f'Médiane: {mediane:.2f}')
ax1.set_xlabel('Notes')
ax1.set_ylabel('Fréquence')
ax1.set_xlim(0, 20)
ax1.set_title('Distribution des Notes avec Ajustement Gaussien')
ax1.legend()
ax1.grid(axis='y', alpha=0.3)


# 1. Diagramme circulaire (répartition par tranches)
ax2 = plt.subplot(2, 3, 2)
couleurs = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#95a5a6']
valeurs_tranches = list(tranches.values())
labels_tranches = [f'{k}\n({v})' for k, v in tranches.items()]
ax2.pie(valeurs_tranches, labels=labels_tranches, colors=couleurs, autopct='%1.1f%%', startangle=90)
ax2.set_title('Répartition par Niveau')

# 3. Tableau statistique
ax5 = plt.subplot(2, 3, 5)
ax5.axis('off')
stats_data = [
    ['Statistique', 'Valeur'],
    ['Effectif', f'{effectif}'],
    ['Moyenne', f'{moyenne:.2f}'],
    ['Médiane', f'{mediane:.2f}'],
    ['Écart-type', f'{ecart_type:.2f}'],
    ['Note minimale', f'{note_min:.2f}'],
    ['Note maximale', f'{note_maximale:.2f}'],
    ['Taux de réussite', f'{len([n for n in notes if n >= 10]) / effectif * 100:.1f}%']
]
table = ax5.table(cellText=stats_data, cellLoc='left', loc='center',
                  colWidths=[0.6, 0.4], bbox=[0, 0, 1, 1])
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 2)
for i in range(len(stats_data)):
    if i == 0:
        table[(i, 0)].set_facecolor('#3498db')
        table[(i, 1)].set_facecolor('#3498db')
        table[(i, 0)].set_text_props(weight='bold', color='white')
        table[(i, 1)].set_text_props(weight='bold', color='white')
    else:
        table[(i, 0)].set_facecolor('#ecf0f1')
        table[(i, 1)].set_facecolor('#ffffff')
ax5.set_title('Statistiques Descriptives', pad=20, fontweight='bold')

# 4. Graphique en barres horizontales (Top/Flop)
ax6 = plt.subplot(2, 3, 4)
categories = list(tranches.keys())
valeurs = list(tranches.values())
colors_bar = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#95a5a6']
ax6.barh(categories, valeurs, color=colors_bar, edgecolor='black', alpha=0.7)
ax6.set_xlabel('Nombre d\'étudiants')
ax6.set_title('Répartition Détaillée')
ax6.grid(axis='x', alpha=0.3)
for i, v in enumerate(valeurs):
    ax6.text(v + 0.1, i, str(v), va='center', fontweight='bold')

plt.tight_layout()
plt.show()

# ============================================
# AFFICHAGE CONSOLE
# ============================================
print("="*50)
print("ANALYSE DES NOTES")
print("="*50)
print(f"Effectif total      : {effectif}")
print(f"Moyenne             : {moyenne:.2f}/{note_max}")
print(f"Médiane             : {mediane:.2f}")
print(f"Écart-type          : {ecart_type:.2f}")
print(f"Note minimale       : {note_min}")
print(f"Note maximale       : {note_maximale}")
print(f"Taux de réussite    : {len([n for n in notes if n >= 10]) / effectif * 100:.1f}%")
print("="*50)
