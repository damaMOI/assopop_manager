import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

st.title("📦 Gestion des stocks BabyPop")
st.info("Module en cours de construction...")

# ── Fichier de données ──────────────────────────────────────────────
DATA_FILE = "data/stocks.csv"

def charger_stocks():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Article", "Categorie", "Quantite", "Seuil_Alerte", "Derniere_MAJ"])

def sauvegarder_stocks(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

# ── Page ────────────────────────────────────────────────────────────
st.title("📦 Gestion des stocks BabyPop")

df = charger_stocks()

# ── Alertes ─────────────────────────────────────────────────────────
alertes = df[df["Quantite"] <= df["Seuil_Alerte"]] if not df.empty else pd.DataFrame()
if not alertes.empty:
    st.error(f"⚠️ {len(alertes)} article(s) en rupture ou stock bas !")
    for _, row in alertes.iterrows():
        st.warning(f"**{row['Article']}** — {int(row['Quantite'])} restant(s) (seuil : {int(row['Seuil_Alerte'])})")
    st.divider()

# ── Métriques ───────────────────────────────────────────────────────
if not df.empty:
    col1, col2, col3 = st.columns(3)
    col1.metric("Articles suivis", len(df))
    col2.metric("En alerte", len(alertes))
    col3.metric("Stock total", int(df["Quantite"].sum()))
    st.divider()

# ── Tableau des stocks ──────────────────────────────────────────────
st.subheader("📋 Tableau des stocks")

if df.empty:
    st.info("Aucun article pour l'instant. Ajoutez-en ci-dessous !")
else:
    def colorier(row):
        if row["Quantite"] <= row["Seuil_Alerte"]:
            return ["background-color: #ffe0e0"] * len(row)
        elif row["Quantite"] <= row["Seuil_Alerte"] * 1.5:
            return ["background-color: #fff8e0"] * len(row)
        return [""] * len(row)

    st.dataframe(df.style.apply(colorier, axis=1), use_container_width=True, hide_index=True)

    # Export CSV
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Exporter en CSV", csv, "stocks_babypop.csv", "text/csv")

# ── Graphique ───────────────────────────────────────────────────────
if not df.empty:
    st.divider()
    st.subheader("📊 Visualisation des stocks")
    fig = px.bar(
        df.sort_values("Quantite"),
        x="Quantite",
        y="Article",
        color="Categorie",
        orientation="h",
        title="Quantités disponibles par article",
    )
    fig.add_vline(x=df["Seuil_Alerte"].mean(), line_dash="dash",
                  line_color="red", annotation_text="Seuil moyen")
    st.plotly_chart(fig, use_container_width=True)

# ── Formulaire d'ajout ──────────────────────────────────────────────
st.divider()
st.subheader("➕ Ajouter / modifier un article")

with st.form("ajout_article"):
    col1, col2 = st.columns(2)
    with col1:
        article = st.text_input("Nom de l'article", placeholder="ex: Couches taille 2")
        categorie = st.selectbox("Catégorie", ["Couches", "Lait", "Vêtements", "Accessoires", "Hygiène", "Autre"])
    with col2:
        quantite = st.number_input("Quantité disponible", min_value=0, step=1)
        seuil = st.number_input("Seuil d'alerte", min_value=1, step=1, value=5)

    submitted = st.form_submit_button("✅ Enregistrer", use_container_width=True)

    if submitted:
        if not article.strip():
            st.error("Le nom de l'article est obligatoire.")
        else:
            now = datetime.now().strftime("%d/%m/%Y %H:%M")
            if not df.empty and article in df["Article"].values:
                df.loc[df["Article"] == article, ["Quantite", "Seuil_Alerte", "Derniere_MAJ"]] = [quantite, seuil, now]
                st.success(f"Article **{article}** mis à jour !")
            else:
                nouvelle_ligne = pd.DataFrame([{
                    "Article": article, "Categorie": categorie,
                    "Quantite": quantite, "Seuil_Alerte": seuil, "Derniere_MAJ": now
                }])
                df = pd.concat([df, nouvelle_ligne], ignore_index=True)
                st.success(f"Article **{article}** ajouté !")
            sauvegarder_stocks(df)
            st.rerun()

# ── Suppression ─────────────────────────────────────────────────────
if not df.empty:
    st.divider()
    st.subheader("🗑️ Supprimer un article")
    article_a_suppr = st.selectbox("Choisir l'article à supprimer", df["Article"].tolist())
    if st.button("Supprimer", type="secondary"):
        df = df[df["Article"] != article_a_suppr]
        sauvegarder_stocks(df)
        st.success(f"**{article_a_suppr}** supprimé.")
        st.rerun()