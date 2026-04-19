import streamlit as st
import os
import random
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
import io

# ── Mode simulation ─────────────────────────────────────────────────
ARTICLES_SIMULATION = {
    "Vie de l'association": """## Une équipe soudée au service de tous

Chaque semaine, ce sont des dizaines de bénévoles qui se mobilisent avec enthousiasme pour accueillir, écouter et accompagner les personnes qui poussent la porte de notre association.

Ce mois-ci, nous avons eu la chance d'accueillir cinq nouveaux bénévoles, venus apporter leur énergie et leur générosité à notre équipe déjà formidable. Leur intégration s'est faite naturellement, portée par la bienveillance qui caractérise notre collectif.

Ensemble, nous avons accompagné plus de 150 familles, distribué des centaines de repas et offert bien plus que des biens matériels : de l'écoute, du respect et de la dignité.

**Merci à chacun d'entre vous.** Votre engagement fait la différence chaque jour.""",

    "BabyPop — Actualités": """## BabyPop : un souffle de générosité pour nos tout-petits

L'espace BabyPop a connu un mois exceptionnel grâce à la générosité de nombreux donateurs qui ont répondu présent à notre appel.

Nous avons reçu plus de 200 paquets de couches, du lait infantile, des vêtements de naissance et de nombreux accessoires bébé en très bon état. Ces dons permettront d'accompagner une vingtaine de familles supplémentaires dans les semaines à venir.

Un grand merci aux écoles, entreprises et particuliers qui ont organisé des collectes en notre faveur. Votre solidarité touche directement la vie de bébés et de parents souvent épuisés.

**Vous souhaitez donner ou devenir bénévole BabyPop ?** Contactez-nous, nous avons besoin de vous !""",

    "Témoignage bénévole": """## Marie, bénévole depuis 3 ans : "Ici, on reçoit autant qu'on donne"

Marie a rejoint l'association un peu par hasard, suite à un flyer glissé dans sa boîte aux lettres. Trois ans plus tard, elle ne manquerait sa permanence du mercredi pour rien au monde.

*"Au début, j'avais peur de ne pas savoir quoi dire, de ne pas être à la hauteur. Et puis j'ai compris que l'essentiel, c'est d'être là, vraiment là. Un sourire, une oreille attentive, ça change tout."*

Ce qui la touche le plus ? Les liens qui se créent, la confiance qui s'installe semaine après semaine. *"Certaines personnes deviennent presque des amis. On partage des nouvelles, on célèbre les petites victoires ensemble."*

**Vous aussi, rejoignez l'aventure.** Une heure par semaine peut transformer une vie — la vôtre et celle des autres.""",

    "Appel aux dons": """## Ensemble, faisons la différence cet hiver

L'hiver approche et avec lui, les besoins se font plus pressants. Chauffage, alimentation, vêtements chauds : les familles que nous accompagnons font face à des choix difficiles chaque jour.

Cette année, notre objectif est d'accompagner 20% de familles supplémentaires. Pour y parvenir, nous avons besoin de vous. Chaque don, qu'il soit financier ou en nature, est précieux et utilisé directement sur le terrain.

Vêtements d'hiver, conserves, produits d'hygiène, jouets pour les enfants : consultez notre liste de besoins sur notre site et dans nos locaux. Rien ne se perd, tout se transforme en aide concrète.

**Faites un don, partagez notre appel, parlez de nous autour de vous.** Ensemble, personne ne devrait avoir froid cet hiver.""",

    "Événement à venir": """## Grande collecte solidaire — Samedi 15 novembre

Notez la date dans vos agendas ! Le samedi 15 novembre, notre association organise sa grande collecte solidaire annuelle sur la place du marché central.

De 9h à 17h, venez déposer vos dons : vêtements en bon état, jouets, livres, produits alimentaires non périssables et articles bébé. Une équipe de bénévoles vous accueillera avec le sourire tout au long de la journée.

Au programme également : animations pour les enfants, buvette solidaire et témoignages de bénéficiaires et bénévoles. Un moment de partage et de convivialité ouvert à tous.

**Venez nombreux et parlez-en autour de vous !** Chaque geste compte, chaque sourire aussi.""",

    "Bilan mensuel": """## Bilan d'octobre : un mois de mobilisation intense

Le mois d'octobre a été particulièrement chargé pour notre équipe, mais riche en rencontres et en solidarité.

Nous avons accueilli 187 familles, soit une augmentation de 12% par rapport au mois précédent. 43 bénévoles ont assuré les permanences, totalisant plus de 380 heures de présence bénévole. L'espace BabyPop a quant à lui accompagné 28 familles avec de jeunes enfants.

Côté stocks, nous avons distribué l'équivalent de 2,4 tonnes de denrées alimentaires et traité plus de 800 articles vestimentaires. Nos réserves sont actuellement correctes, mais nous restons attentifs aux besoins qui augmentent avec l'arrivée du froid.

**Merci à tous nos bénévoles, donateurs et partenaires.** Votre soutien est le moteur de notre action quotidienne.""",

    "Autre": """## Ensemble, construisons quelque chose de grand

Notre association grandit, évolue et s'adapte en permanence aux besoins de ceux qui nous font confiance. Chaque jour apporte son lot de défis, mais aussi de belles surprises et de moments qui réchauffent le cœur.

Nous sommes convaincus que la solidarité n'est pas une option, c'est un choix que nous faisons collectivement, chaque jour, en choisissant de voir l'autre, de l'écouter et de l'accompagner.

Cette dynamique est possible grâce à vous : bénévoles, donateurs, partenaires et sympathisants. Vous êtes la force invisible qui rend tout cela possible.

**Continuons ensemble.** Le chemin est encore long, mais il est beau."""
}

def generer_article_simulation(rubrique, consignes, ton):
    base = ARTICLES_SIMULATION.get(rubrique, ARTICLES_SIMULATION["Autre"])
    intro = f"> *Article généré en mode simulation — ton : {ton}*\n> *Consignes : {consignes[:80]}...*\n\n"
    return intro + base

# ── Export PDF ──────────────────────────────────────────────────────
def generer_pdf(titre_journal, articles):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            rightMargin=2.5*cm, leftMargin=2.5*cm,
                            topMargin=2.5*cm, bottomMargin=2.5*cm)
    styles = getSampleStyleSheet()
    style_titre = ParagraphStyle('Titre', parent=styles['Title'], fontSize=20, spaceAfter=6)
    style_date = ParagraphStyle('Date', parent=styles['Normal'], fontSize=10, textColor='grey', spaceAfter=20)
    style_rubrique = ParagraphStyle('Rubrique', parent=styles['Heading1'], fontSize=14, spaceAfter=6)
    style_corps = ParagraphStyle('Corps', parent=styles['Normal'], fontSize=11, leading=16, spaceAfter=12)

    def nettoyer(texte):
        import re
        texte = re.sub(r'\*\*(.+?)\*\*', r'\1', texte)
        texte = re.sub(r'\*(.+?)\*', r'\1', texte)
        texte = re.sub(r'#{1,6}\s?', '', texte)
        texte = re.sub(r'^>\s?', '', texte, flags=re.MULTILINE)
        texte = re.sub(r'<[^>]+>', '', texte)
        return texte.strip()

    story = []
    story.append(Paragraph(titre_journal, style_titre))
    story.append(Paragraph(datetime.now().strftime("Édition du %d %B %Y"), style_date))

    for article in articles:
        story.append(Paragraph(article["rubrique"], style_rubrique))
        lignes = nettoyer(article["contenu"]).split("\n")
        for ligne in lignes:
            ligne = ligne.strip()
            if ligne:
                story.append(Paragraph(ligne, style_corps))
        story.append(Spacer(1, 0.5*cm))

    doc.build(story)
    buffer.seek(0)
    return buffer
# ── Page ────────────────────────────────────────────────────────────
st.title("📰 Journal interne IA")
st.caption("Rédigez et exportez votre journal associatif avec l'aide de l'IA")

st.info("🔧 **Mode simulation activé** — Les articles sont pré-rédigés. Activez l'API Anthropic pour la génération IA réelle.")

if "articles" not in st.session_state:
    st.session_state.articles = []

st.subheader("⚙️ Paramètres du journal")
titre_journal = st.text_input("Titre du journal", value="Le Journal de l'Association")

st.divider()

st.subheader("✍️ Rédiger un article")

col1, col2 = st.columns(2)
with col1:
    rubrique = st.selectbox("Rubrique", list(ARTICLES_SIMULATION.keys()))
    ton = st.selectbox("Ton de l'article", [
        "Chaleureux et humain",
        "Informatif et neutre",
        "Mobilisateur et engagé",
        "Festif et enthousiaste"
    ])
with col2:
    consignes = st.text_area(
        "Décris le contenu souhaité",
        placeholder="ex: Présenter le bilan de novembre : 120 familles accueillies, nouveau stock de couches reçu, remerciements aux bénévoles.",
        height=140
    )

if st.button("✨ Générer l'article", type="primary", use_container_width=True):
    if not consignes.strip():
        st.error("Décris le contenu souhaité avant de générer.")
    else:
        with st.spinner("Rédaction en cours..."):
            contenu = generer_article_simulation(rubrique, consignes, ton)
            st.session_state["dernier_article"] = {
                "rubrique": rubrique,
                "contenu": contenu
            }
        st.rerun()

if "dernier_article" in st.session_state:
    st.subheader("📄 Article généré")
    st.markdown(st.session_state["dernier_article"]["contenu"])
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Ajouter au journal", use_container_width=True):
            st.session_state.articles.append(st.session_state["dernier_article"])
            del st.session_state["dernier_article"]
            st.success("Article ajouté !")
            st.rerun()
    with col2:
        if st.button("🔄 Régénérer", use_container_width=True):
            del st.session_state["dernier_article"]
            st.rerun()

st.divider()

st.subheader(f"📋 Journal en cours — {len(st.session_state.articles)} article(s)")

if not st.session_state.articles:
    st.info("Aucun article pour l'instant. Génère et ajoute des articles ci-dessus !")
else:
    for i, article in enumerate(st.session_state.articles):
        with st.expander(f"📌 {article['rubrique']}"):
            st.markdown(article["contenu"])
            if st.button("🗑️ Supprimer", key=f"suppr_{i}"):
                st.session_state.articles.pop(i)
                st.rerun()

    st.divider()

    st.subheader("📥 Exporter le journal en PDF")
    if st.button("Générer le PDF", type="primary", use_container_width=True):
        with st.spinner("Génération du PDF..."):
            pdf_buffer = generer_pdf(titre_journal, st.session_state.articles)
            st.download_button(
                label="⬇️ Télécharger le journal PDF",
                data=pdf_buffer,
                file_name=f"journal_{datetime.now().strftime('%Y%m')}.pdf",
                mime="application/pdf",
                use_container_width=True
            )