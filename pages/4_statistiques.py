import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import date

st.title("📊 Tableau de bord global")
st.caption("Vue d'ensemble de l'activité de l'association")

# ── Chargement des données ──────────────────────────────────────────
stocks_file = "data/stocks.csv"
benef_file = "data/beneficiaires.csv"

stocks_ok = os.path.exists(stocks_file)
benef_ok = os.path.exists(benef_file)

# ── Métriques globales ──────────────────────────────────────────────
st.subheader("🔢 Chiffres clés")

col1, col2, col3, col4 = st.columns(4)

if stocks_ok:
    df_stocks = pd.read_csv(stocks_file)
    alertes = df_stocks[df_stocks["Quantite"] <= df_stocks["Seuil_Alerte"]]
    col1.metric("Articles en stock", len(df_stocks))
    col2.metric("⚠️ En alerte", len(alertes), delta=f"-{len(alertes)}" if len(alertes) > 0 else None, delta_color="inverse")
else:
    col1.metric("Articles en stock", "—")
    col2.metric("⚠️ En alerte", "—")

if benef_ok:
    df_benef = pd.read_csv(benef_file)
    df_benef["Date"] = pd.to_datetime(df_benef["Date"])
    aujourd_hui = pd.Timestamp(date.today())
    cette_semaine = df_benef[df_benef["Date"] >= aujourd_hui - pd.Timedelta(days=7)]
    col3.metric("Total passages", len(df_benef))
    col4.metric("Cette semaine", len(cette_semaine))
else:
    col3.metric("Total passages", "—")
    col4.metric("Cette semaine", "—")

st.divider()

# ── Graphiques côte à côte ──────────────────────────────────────────
col_g, col_d = st.columns(2)

with col_g:
    st.subheader("📦 État des stocks")
    if stocks_ok and not df_stocks.empty:
        df_stocks["Statut"] = df_stocks.apply(
            lambda r: "🔴 Rupture" if r["Quantite"] <= r["Seuil_Alerte"]
            else ("🟡 Bas" if r["Quantite"] <= r["Seuil_Alerte"] * 1.5 else "🟢 OK"),
            axis=1
        )
        fig = px.bar(
            df_stocks.sort_values("Quantite"),
            x="Quantite", y="Article",
            color="Statut",
            orientation="h",
            color_discrete_map={"🔴 Rupture": "#E24B4A", "🟡 Bas": "#EF9F27", "🟢 OK": "#639922"}
        )
        fig.update_layout(showlegend=True, height=350)
        st.plotly_chart(fig, use_container_width=True)

        # Catégories
        par_cat = df_stocks.groupby("Categorie")["Quantite"].sum().reset_index()
        fig2 = px.pie(par_cat, names="Categorie", values="Quantite", title="Répartition par catégorie")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Aucun stock enregistré.")

with col_d:
    st.subheader("👥 Activité bénéficiaires")
    if benef_ok and not df_benef.empty:
        # Passages par jour
        par_jour = df_benef.groupby(df_benef["Date"].dt.date).size().reset_index(name="Passages")
        par_jour.columns = ["Date", "Passages"]
        fig3 = px.line(par_jour, x="Date", y="Passages", title="Évolution des passages", markers=True)
        fig3.update_traces(line_color="#7F77DD")
        fig3.update_layout(height=350)
        st.plotly_chart(fig3, use_container_width=True)

        # Motifs
        par_motif = df_benef["Motif"].value_counts().reset_index()
        par_motif.columns = ["Motif", "Nombre"]
        fig4 = px.pie(par_motif, names="Motif", values="Nombre", title="Motifs de visite")
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("Aucun passage enregistré.")

st.divider()

# ── Alertes stocks critiques ────────────────────────────────────────
if stocks_ok and not df_stocks.empty:
    alertes = df_stocks[df_stocks["Quantite"] <= df_stocks["Seuil_Alerte"]]
    if not alertes.empty:
        st.subheader("🚨 Articles en rupture")
        for _, row in alertes.iterrows():
            st.error(f"**{row['Article']}** ({row['Categorie']}) — {int(row['Quantite'])} restant(s) | Seuil : {int(row['Seuil_Alerte'])}")
    else:
        st.success("✅ Tous les stocks sont au-dessus des seuils d'alerte !")

# ── Derniers passages ───────────────────────────────────────────────
if benef_ok and not df_benef.empty:
    st.divider()
    st.subheader("🕐 Derniers passages enregistrés")
    derniers = df_benef.sort_values("Date", ascending=False).head(5).copy()
    derniers["Date"] = derniers["Date"].dt.strftime("%d/%m/%Y")
    st.dataframe(derniers, use_container_width=True, hide_index=True)