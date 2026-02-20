import streamlit as st
import pandas as pd

st.title("🏆 Classement du Tournoi")

# Création des données
equipes = [f"Équipe {i}" for i in range(1, 21)]
data = {
    "Rang": range(1, 21),
    "Équipe": equipes,
    "MJ": [0]*20,
    "Points": [0]*20,
    "Diff": [0]*20
}

df = pd.DataFrame(data)

# Fonction pour mettre de la couleur selon le rang
def highlight_status(row):
    if row['Rang'] <= 8:
        return ['background-color: #d4edda'] * len(row) # Vert pour qualifiés
    elif 9 <= row['Rang'] <= 16:
        return ['background-color: #d1ecf1'] * len(row) # Bleu pour barrages
    else:
        return ['background-color: #f8d7da'] * len(row) # Rouge pour éliminés

# Affichage du tableau stylisé
st.write("### 📊 Tableau des scores")
st.table(df.style.apply(highlight_status, axis=1))

st.info("🟢 Top 8 : Qualifiés | 🔵 9-16 : Barrages | 🔴 17-20 : Éliminés")
