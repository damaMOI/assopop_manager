import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(
    page_title="AssoPop Manager",
    page_icon="🤝",
    layout="wide"
)

# ── CSS personnalisé ────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf1 100%);
    }
    .carte {
        border-radius: 16px;
        padding: 28px 24px;
        margin: 8px 0;
        color: white;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }
    .carte:hover { transform: translateY(-4px); }
    .carte-stocks  { background: linear-gradient(135deg, #667eea, #764ba2); }
    .carte-benef   { background: linear-gradient(135deg, #11998e, #38ef7d); }
    .carte-journal { background: linear-gradient(135deg, #f7971e, #ffd200); }
    .carte-stats   { background: linear-gradient(135deg, #ee0979, #ff6a00); }
    .carte-titre { font-size: 1.3rem; font-weight: 700; margin-bottom: 10px; }
    .carte-desc  { font-size: 0.92rem; opacity: 0.92; line-height: 1.5; flex-grow: 1; }
    .carte-icone { font-size: 2.5rem; margin-bottom: 12px; }
    .header-bloc {
        background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
        border-radius: 20px;
        padding: 20px 40px 28px;
        margin-bottom: 32px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
    }
    .header-bloc svg { max-width: 600px; margin: 0 auto; display: block; }
    .badge {
        display: inline-block;
        background: rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.8rem;
        margin-top: 12px;
    }
    .section-titre {
        font-size: 1.1rem;
        font-weight: 600;
        color: #444;
        margin: 24px 0 12px;
        border-left: 4px solid #667eea;
        padding-left: 12px;
    }
    .footer {
        text-align: center;
        color: #999;
        font-size: 0.82rem;
        margin-top: 40px;
        padding: 20px;
        border-top: 1px solid #ddd;
    }
</style>
""", unsafe_allow_html=True)

# ── Header avec logo ────────────────────────────────────────────────
logo_path = "assets/logo.svg"
if os.path.exists(logo_path):
    st.image(logo_path, use_container_width=True)
# ── Modules ─────────────────────────────────────────────────────────
st.markdown('<div class="section-titre">Modules disponibles</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""<div class="carte carte-stocks">
        <div class="carte-icone">📦</div>
        <div class="carte-titre">Stocks BabyPop</div>
        <div class="carte-desc">Suivi des couches, laits et accessoires bébé. Alertes de rupture et export CSV.</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/1_stocks.py", label="Accéder →", use_container_width=True)

with col2:
    st.markdown("""<div class="carte carte-benef">
        <div class="carte-icone">👥</div>
        <div class="carte-titre">Bénéficiaires</div>
        <div class="carte-desc">Enregistrement anonymisé des passages et statistiques d'affluence.</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/2_beneficiaires.py", label="Accéder →", use_container_width=True)

with col3:
    st.markdown("""<div class="carte carte-journal">
        <div class="carte-icone">📰</div>
        <div class="carte-titre">Journal IA</div>
        <div class="carte-desc">Rédaction assistée par IA et export PDF du journal interne.</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/3_journal.py", label="Accéder →", use_container_width=True)

with col4:
    st.markdown("""<div class="carte carte-stats">
        <div class="carte-icone">📊</div>
        <div class="carte-titre">Statistiques</div>
        <div class="carte-desc">Tableau de bord global avec alertes critiques et graphiques combinés.</div>
    </div>""", unsafe_allow_html=True)
    st.page_link("pages/4_statistiques.py", label="Accéder →", use_container_width=True)

# ── Chiffres rapides ─────────────────────────────────────────────────
st.markdown('<div class="section-titre">Aperçu en temps réel</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

stocks_ok = os.path.exists("data/stocks.csv")
benef_ok  = os.path.exists("data/beneficiaires.csv")

if stocks_ok:
    df_s = pd.read_csv("data/stocks.csv")
    alertes = len(df_s[df_s["Quantite"] <= df_s["Seuil_Alerte"]])
    col1.metric("Articles suivis", len(df_s))
    col2.metric("⚠️ En alerte", alertes)
else:
    col1.metric("Articles suivis", "—")
    col2.metric("⚠️ En alerte", "—")

if benef_ok:
    df_b = pd.read_csv("data/beneficiaires.csv")
    df_b["Date"] = pd.to_datetime(df_b["Date"])
    cette_semaine = len(df_b[df_b["Date"] >= pd.Timestamp(date.today()) - pd.Timedelta(days=7)])
    col3.metric("Total passages", len(df_b))
    col4.metric("Cette semaine", cette_semaine)
else:
    col3.metric("Total passages", "—")
    col4.metric("Cette semaine", "—")

# ── Footer ───────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    AssoPop Manager — Développé par <strong>Damarice Mengba Nkoa</strong> avec ❤️<br>
    Python · Streamlit · Intelligence Artificielle
</div>
""", unsafe_allow_html=True)