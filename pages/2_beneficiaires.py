import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime, date

st.title("👥 Suivi des bénéficiaires")
st.info("Module en cours de construction...")

# ── Fichier de données ──────────────────────────────────────────────
DATA_FILE = "data/beneficiaires.csv"

def charger_passages():
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        df["Date"] = pd.to_datetime(df["Date"])
        return df
    return pd.DataFrame(columns=["Date", "Tranche_Age", "Composition", "Motif", "Remarque"])

def sauvegarder_passages(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

# ── Page ────────────────────────────────────────────────────────────
st.title("👥 Suivi des bénéficiaires")
st.caption("Données anonymisées — aucun nom ni identifiant enregistré")

df = charger_passages()

# ── Métriques ───────────────────────────────────────────────────────
if not df.empty:
    aujourd_hui = pd.Timestamp(date.today())
    cette_semaine = df[df["Date"] >= aujourd_hui - pd.Timedelta(days=7)]
    ce_mois = df[df["Date"].dt.month == aujourd_hui.month]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total passages", len(df))
    col2.metric("Cette semaine", len(cette_semaine))
    col3.metric("Ce mois", len(ce_mois))
    col4.metric("Aujourd'hui", len(df[df["Date"].dt.date == date.today()]))
    st.divider()

# ── Graphiques ──────────────────────────────────────────────────────
if not df.empty:
    st.subheader("📊 Statistiques")
    tab1, tab2, tab3 = st.tabs(["Affluence par jour", "Motifs de visite", "Composition familiale"])

    with tab1:
        par_jour = df.groupby(df["Date"].dt.date).size().reset_index(name="Passages")
        par_jour.columns = ["Date", "Passages"]
        fig = px.bar(par_jour, x="Date", y="Passages", title="Nombre de passages par jour")
        fig.update_traces(marker_color="#7F77DD")
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        par_motif = df["Motif"].value_counts().reset_index()
        par_motif.columns = ["Motif", "Nombre"]
        fig2 = px.pie(par_motif, names="Motif", values="Nombre", title="Répartition par motif de visite")
        st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        par_compo = df["Composition"].value_counts().reset_index()
        par_compo.columns = ["Composition", "Nombre"]
        fig3 = px.bar(par_compo, x="Composition", y="Nombre",
                      title="Composition des foyers", color="Nombre",
                      color_continuous_scale="teal")
        st.plotly_chart(fig3, use_container_width=True)

    st.divider()

# ── Formulaire d'enregistrement ─────────────────────────────────────
st.subheader("➕ Enregistrer un passage")

with st.form("ajout_passage"):
    col1, col2 = st.columns(2)
    with col1:
        date_passage = st.date_input("Date du passage", value=date.today())
        tranche_age = st.selectbox("Tranche d'âge", [
            "Moins de 25 ans", "25-40 ans", "41-60 ans", "Plus de 60 ans", "Non renseigné"
        ])
        composition = st.selectbox("Composition du foyer", [
            "Personne seule", "Couple sans enfant", "Famille monoparentale",
            "Couple avec enfant(s)", "Autre"
        ])
    with col2:
        motif = st.selectbox("Motif principal de la visite", [
            "Aide alimentaire", "BabyPop", "Aide vestimentaire",
            "Accompagnement social", "Autre"
        ])
        remarque = st.text_area("Remarque (optionnel)", placeholder="Besoin particulier, orientation...", height=120)

    submitted = st.form_submit_button("✅ Enregistrer le passage", use_container_width=True)

    if submitted:
        nouveau = pd.DataFrame([{
            "Date": pd.Timestamp(date_passage),
            "Tranche_Age": tranche_age,
            "Composition": composition,
            "Motif": motif,
            "Remarque": remarque
        }])
        df = pd.concat([df, nouveau], ignore_index=True)
        sauvegarder_passages(df)
        st.success("Passage enregistré avec succès !")
        st.rerun()

# ── Historique ──────────────────────────────────────────────────────
if not df.empty:
    st.divider()
    st.subheader("📋 Historique des passages")

    col1, col2 = st.columns(2)
    with col1:
        filtre_motif = st.multiselect("Filtrer par motif", df["Motif"].unique().tolist())
    with col2:
        filtre_compo = st.multiselect("Filtrer par composition", df["Composition"].unique().tolist())

    df_affiche = df.copy()
    if filtre_motif:
        df_affiche = df_affiche[df_affiche["Motif"].isin(filtre_motif)]
    if filtre_compo:
        df_affiche = df_affiche[df_affiche["Composition"].isin(filtre_compo)]

    df_affiche = df_affiche.sort_values("Date", ascending=False)
    df_affiche["Date"] = df_affiche["Date"].dt.strftime("%d/%m/%Y")
    st.dataframe(df_affiche, use_container_width=True, hide_index=True)

    csv = df_affiche.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Exporter en CSV", csv, "beneficiaires.csv", "text/csv")