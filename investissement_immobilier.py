import streamlit as st
import pandas as pd
import numpy as np
import numpy_financial as npf
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

st.set_page_config(
    page_title="Simulateur Investissement Immobilier Pro",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Simulateur d'Investissement Immobilier - Analyse Complète")
st.markdown("---")

# Sidebar pour les paramètres
st.sidebar.header("📊 Paramètres de l'investissement")
st.sidebar.info("💡 Ajout du revenu mensuel pour calculer le taux d'effort")
revenu_mensuel_investisseur = st.sidebar.number_input(
    "Votre revenu mensuel net €", 
    min_value=0, 
    value=3500, 
    step=100,
    help="Pour calculer le taux d'effort et la capacité d'emprunt"
)

# Colonnes principales
col1, col2, col3 = st.columns(3)

with col1:
    st.header("💰 Prix et financement")
    
    prix_achat = st.number_input(
        "Prix d'achat (hors frais de notaire) €", 
        min_value=0, 
        value=200000, 
        step=1000,
        help="Prix d'achat du bien immobilier sans les frais de notaire"
    )
    
    # Calcul automatique des frais de notaire
    type_bien = st.radio("Type de bien", ["Ancien", "Neuf"])
    if type_bien == "Ancien":
        taux_notaire = 0.08  # Environ 8% pour l'ancien
    else:
        taux_notaire = 0.03  # Environ 3% pour le neuf
    
    frais_notaire = prix_achat * taux_notaire
    st.info(f"📝 Frais de notaire estimés: {frais_notaire:,.0f} €")
    
    cout_travaux = st.number_input(
        "Coût des travaux €", 
        min_value=0, 
        value=10000, 
        step=500,
        help="Montant total des travaux à réaliser"
    )
    
    cout_total = prix_achat + frais_notaire + cout_travaux
    st.success(f"💵 Coût total du projet: {cout_total:,.0f} €")
    
    st.subheader("🏦 Financement")
    
    apport = st.number_input(
        "Apport personnel €", 
        min_value=0, 
        value=30000, 
        step=1000,
        help="Montant de votre apport personnel"
    )
    
    montant_emprunt = cout_total - apport
    st.info(f"🏦 Montant à emprunter: {montant_emprunt:,.0f} €")
    
    taux_credit = st.slider(
        "Taux d'intérêt annuel (%)", 
        min_value=0.0, 
        max_value=10.0, 
        value=4.0, 
        step=0.1,
        help="Taux d'intérêt annuel du crédit immobilier"
    )
    
    duree_credit = st.slider(
        "Durée du crédit (années)", 
        min_value=1, 
        max_value=30, 
        value=20, 
        step=1
    )

with col2:
    st.header("🏘️ Revenus et charges")
    
    loyer_mensuel = st.number_input(
        "Loyer mensuel €", 
        min_value=0, 
        value=1200, 
        step=50,
        help="Loyer mensuel charges comprises"
    )
    
    taux_vacance = st.slider(
        "Taux de vacance locative (%)", 
        min_value=0, 
        max_value=50, 
        value=5, 
        step=1,
        help="Pourcentage du temps où le bien est vacant"
    )
    
    st.subheader("📋 Charges annuelles")
    
    charges_copro = st.number_input(
        "Charges de copropriété annuelles €", 
        min_value=0, 
        value=1200, 
        step=100,
        help="Charges de copropriété annuelles"
    )
    
    taxe_fonciere = st.number_input(
        "Taxe foncière annuelle €", 
        min_value=0, 
        value=1000, 
        step=50,
        help="Taxe foncière année 1 (augmentation 2%/an)"
    )
    
    assurance_pno = st.number_input(
        "Assurance PNO annuelle €", 
        min_value=0, 
        value=200, 
        step=50,
        help="Assurance Propriétaire Non Occupant"
    )
    
    frais_gestion = st.number_input(
        "Frais de gestion annuels €", 
        min_value=0, 
        value=0, 
        step=100,
        help="Si gestion locative déléguée"
    )
    
    provision_travaux = st.number_input(
        "Provision travaux annuelle €", 
        min_value=0, 
        value=500, 
        step=100,
        help="Provision pour travaux et entretien"
    )

with col3:
    st.header("⚙️ Paramètres avancés")
    
    st.subheader("📈 Évolution des paramètres")
    
    evolution_loyer = st.slider(
        "Évolution annuelle du loyer (%)", 
        min_value=-5.0, 
        max_value=10.0, 
        value=2.0, 
        step=0.5,
        help="Augmentation annuelle prévisionnelle du loyer"
    )
    
    evolution_prix = st.slider(
        "Évolution annuelle du prix du bien (%)", 
        min_value=-5.0, 
        max_value=10.0, 
        value=2.5, 
        step=0.5,
        help="Augmentation annuelle de la valeur du bien"
    )
    
    st.subheader("💳 Fiscalité")
    
    regime_fiscal = st.selectbox(
        "Régime fiscal",
        ["Micro-foncier (30% abattement)", "Réel", "LMNP réel"]
    )
    
    tmi = st.slider(
        "Tranche Marginale d'Imposition (%)", 
        min_value=0, 
        max_value=45, 
        value=30, 
        step=1,
        help="Votre taux marginal d'imposition"
    )
    
    prelevements_sociaux = 17.2  # Taux fixe
    st.info(f"Prélèvements sociaux: {prelevements_sociaux}%")
    
    duree_simulation = st.slider(
        "Durée de simulation (années)", 
        min_value=1, 
        max_value=30, 
        value=10, 
        step=1
    )

# Calculs
st.markdown("---")
st.header("📊 Analyse complète de la rentabilité")

# Calcul de la mensualité de crédit
if montant_emprunt > 0 and taux_credit > 0:
    taux_mensuel = taux_credit / 100 / 12
    nb_mois = duree_credit * 12
    mensualite = montant_emprunt * (taux_mensuel * (1 + taux_mensuel)**nb_mois) / ((1 + taux_mensuel)**nb_mois - 1)
else:
    mensualite = 0

# Calcul des revenus et charges annuels
loyer_annuel_brut = loyer_mensuel * 12
loyer_annuel_net = loyer_annuel_brut * (1 - taux_vacance/100)
charges_annuelles = charges_copro + taxe_fonciere + assurance_pno + frais_gestion + provision_travaux

# Création du tableau de simulation détaillé
simulation = []
solde_emprunt = montant_emprunt
valeur_bien = prix_achat
cumul_effort_epargne = 0

for annee in range(1, duree_simulation + 1):
    # Évolution des paramètres
    loyer_annee = loyer_annuel_net * (1 + evolution_loyer/100)**(annee-1)
    taxe_fonciere_annee = taxe_fonciere * (1.02)**(annee-1)  # Augmentation fixe de 2%
    charges_annee = charges_annuelles - taxe_fonciere + taxe_fonciere_annee
    valeur_bien_annee = prix_achat * (1 + evolution_prix/100)**(annee-1)
    
    # Calcul des intérêts et capital remboursé
    if annee <= duree_credit and montant_emprunt > 0:
        interets_annee = solde_emprunt * (taux_credit/100)
        capital_rembourse = mensualite * 12 - interets_annee
        solde_emprunt = max(0, solde_emprunt - capital_rembourse)
        credit_annuel = mensualite * 12
    else:
        interets_annee = 0
        capital_rembourse = 0
        credit_annuel = 0
    
    # Calcul du résultat avant impôts
    resultat_avant_impot = loyer_annee - charges_annee - credit_annuel
    
    # Calcul de l'imposition selon le régime
    if regime_fiscal == "Micro-foncier (30% abattement)":
        base_imposable = loyer_annee * 0.7
        impots = base_imposable * (tmi/100 + prelevements_sociaux/100)
    elif regime_fiscal == "Réel":
        base_imposable = loyer_annee - charges_annee - interets_annee
        if base_imposable > 0:
            impots = base_imposable * (tmi/100 + prelevements_sociaux/100)
        else:
            impots = 0
    else:  # LMNP réel
        # Simplification : amortissement sur 20 ans
        amortissement = prix_achat / 20
        base_imposable = max(0, loyer_annee - charges_annee - amortissement)
        impots = base_imposable * (tmi/100 + prelevements_sociaux/100)
    
    # Cash-flow net
    cashflow_net = loyer_annee - charges_annee - credit_annuel - impots
    
    # Effort d'épargne (si cashflow négatif)
    effort_epargne = abs(min(0, cashflow_net))
    cumul_effort_epargne += effort_epargne
    
    # Plus-value latente
    plus_value_latente = valeur_bien_annee - prix_achat
    
    simulation.append({
        'Année': annee,
        'Loyer net': loyer_annee,
        'Charges': charges_annee,
        'Intérêts': interets_annee,
        'Capital remboursé': capital_rembourse,
        'Crédit': credit_annuel,
        'Impôts': impots,
        'Cash-flow': cashflow_net,
        'Effort épargne': effort_epargne,
        'Valeur du bien': valeur_bien_annee,
        'Solde emprunt': solde_emprunt,
        'Plus-value latente': plus_value_latente
    })

df_simulation = pd.DataFrame(simulation)

# ==== SECTION 1: INDICATEURS DE BASE ====
st.markdown("---")
st.subheader("🧮 1. Indicateurs de base")

col_base1, col_base2, col_base3, col_base4 = st.columns(4)

with col_base1:
    rendement_brut = (loyer_annuel_brut / cout_total) * 100
    st.metric(
        "Rendement brut", 
        f"{rendement_brut:.2f}%",
        help="Loyer annuel / Prix total × 100"
    )

with col_base2:
    rendement_net_charges = ((loyer_annuel_net - charges_annuelles) / cout_total) * 100
    st.metric(
        "Rendement net de charges", 
        f"{rendement_net_charges:.2f}%",
        help="(Loyer net - Charges) / Coût total × 100"
    )

with col_base3:
    # Rendement net-net (après impôt) année 1
    revenu_net_apres_impot_an1 = df_simulation.iloc[0]['Cash-flow'] + df_simulation.iloc[0]['Crédit']
    rendement_net_net = (revenu_net_apres_impot_an1 / cout_total) * 100
    st.metric(
        "Rendement net-net (après impôt)", 
        f"{rendement_net_net:.2f}%",
        help="Revenu net après impôt / Coût total × 100"
    )

with col_base4:
    # Cap rate (taux de capitalisation)
    cap_rate = (loyer_annuel_net - charges_annuelles) / prix_achat * 100
    st.metric(
        "Cap Rate", 
        f"{cap_rate:.2f}%",
        help="(Loyer net - Charges) / Valeur du bien × 100"
    )

# ==== SECTION 2: INDICATEURS DE TRÉSORERIE ====
st.markdown("---")
st.subheader("💸 2. Indicateurs de trésorerie")

col_tres1, col_tres2, col_tres3, col_tres4 = st.columns(4)

with col_tres1:
    cashflow_mensuel_an1 = df_simulation.iloc[0]['Cash-flow'] / 12
    st.metric(
        "Cash-flow mensuel (an 1)", 
        f"{cashflow_mensuel_an1:.0f} €",
        help="Différence entre revenus et dépenses mensuelles"
    )

with col_tres2:
    effort_epargne_mensuel = df_simulation.iloc[0]['Effort épargne'] / 12
    if effort_epargne_mensuel > 0:
        st.metric(
            "Effort d'épargne mensuel", 
            f"{effort_epargne_mensuel:.0f} €",
            help="Montant à ajouter chaque mois si cashflow négatif"
        )
    else:
        st.metric("Effort d'épargne", "0 €", help="Pas d'effort requis")

with col_tres3:
    # Taux d'effort
    if revenu_mensuel_investisseur > 0:
        taux_effort = max(0, (mensualite - loyer_mensuel * (1 - taux_vacance/100))) / revenu_mensuel_investisseur * 100
        st.metric(
            "Taux d'effort", 
            f"{taux_effort:.1f}%",
            help="Part du revenu consacrée au projet"
        )
    else:
        st.metric("Taux d'effort", "N/A", help="Renseignez votre revenu mensuel")

with col_tres4:
    # Capacité d'autofinancement
    capacite_autofinancement = (loyer_annuel_net / (credit_annuel + charges_annuelles)) * 100 if (credit_annuel + charges_annuelles) > 0 else 0
    st.metric(
        "Capacité d'autofinancement", 
        f"{capacite_autofinancement:.0f}%",
        help="Part des dépenses couvertes par les loyers"
    )

# ==== SECTION 3: INDICATEURS SUR CAPITAL INVESTI ====
st.markdown("---")
st.subheader("🏦 3. Indicateurs liés au capital investi")

col_roi1, col_roi2, col_roi3, col_roi4 = st.columns(4)

with col_roi1:
    # ROI simple (Cash-on-cash return)
    roi_simple = (df_simulation.iloc[0]['Cash-flow'] / apport * 100) if apport > 0 else 0
    st.metric(
        "ROI (Cash-on-Cash)", 
        f"{roi_simple:.2f}%",
        help="Cash-flow annuel / Apport × 100"
    )

with col_roi2:
    # ROI ajusté (avec effort d'épargne)
    apport_ajuste = apport + df_simulation.iloc[0]['Effort épargne']
    roi_ajuste = (df_simulation.iloc[0]['Cash-flow'] / apport_ajuste * 100) if apport_ajuste > 0 else 0
    st.metric(
        "ROI ajusté", 
        f"{roi_ajuste:.2f}%",
        help="Cash-flow / (Apport + Effort épargne) × 100"
    )

with col_roi3:
    # Rendement global année 1
    rendement_global_an1 = ((df_simulation.iloc[0]['Cash-flow'] + 
                           df_simulation.iloc[0]['Capital remboursé'] + 
                           df_simulation.iloc[0]['Plus-value latente']) / apport * 100) if apport > 0 else 0
    st.metric(
        "Rendement global (an 1)", 
        f"{rendement_global_an1:.2f}%",
        help="(Cash-flow + Capital + Plus-value) / Apport × 100"
    )

with col_roi4:
    # Plus-value potentielle totale
    plus_value_finale = df_simulation.iloc[-1]['Plus-value latente']
    st.metric(
        f"Plus-value ({duree_simulation} ans)", 
        f"{plus_value_finale:,.0f} €",
        help="Valeur future - Prix d'achat"
    )

# ==== SECTION 4: INDICATEURS DYNAMIQUES (TRI) ====
st.markdown("---")
st.subheader("📈 4. Indicateurs dynamiques (long terme)")

# Préparation des flux pour le calcul du TRI
flux_tri = [-apport]  # Investissement initial
for _, row in df_simulation.iterrows():
    flux_tri.append(row['Cash-flow'])
# Ajout de la revente finale
flux_tri[-1] += df_simulation.iloc[-1]['Valeur du bien'] - df_simulation.iloc[-1]['Solde emprunt']

# Calcul du TRI
try:
    tri = npf.irr(flux_tri) * 100
except:
    tri = 0

# TRI sur capital investi (leveraged IRR)
flux_tri_leveraged = [-apport]
cumul_effort = 0
for _, row in df_simulation.iterrows():
    flux_annuel = row['Cash-flow']
    if flux_annuel < 0:
        cumul_effort += abs(flux_annuel)
        flux_tri_leveraged.append(flux_annuel)
    else:
        flux_tri_leveraged.append(flux_annuel)
flux_tri_leveraged[-1] += df_simulation.iloc[-1]['Valeur du bien'] - df_simulation.iloc[-1]['Solde emprunt']

try:
    tri_leveraged = npf.irr(flux_tri_leveraged) * 100
except:
    tri_leveraged = 0

col_dyn1, col_dyn2, col_dyn3, col_dyn4 = st.columns(4)

with col_dyn1:
    st.metric(
        f"TRI ({duree_simulation} ans)", 
        f"{tri:.2f}%",
        help="Taux de Rendement Interne du projet"
    )

with col_dyn2:
    st.metric(
        "TRI sur capital investi", 
        f"{tri_leveraged:.2f}%",
        help="TRI calculé uniquement sur l'apport personnel"
    )

with col_dyn3:
    cashflow_cumule = df_simulation['Cash-flow'].sum()
    st.metric(
        f"Cash-flow cumulé ({duree_simulation} ans)", 
        f"{cashflow_cumule:,.0f} €",
        help="Somme de tous les cash-flows"
    )

with col_dyn4:
    patrimoine_final = df_simulation.iloc[-1]['Valeur du bien'] - df_simulation.iloc[-1]['Solde emprunt']
    gain_patrimonial = patrimoine_final - apport
    st.metric(
        "Gain patrimonial total", 
        f"{gain_patrimonial:,.0f} €",
        help="Patrimoine net final - Apport initial"
    )

# Graphiques
st.markdown("---")
st.subheader("📊 Visualisations détaillées")

tab1, tab2, tab3, tab4 = st.tabs(["Cash-flow", "Patrimoine", "Composition des flux", "Tableau détaillé"])

with tab1:
    fig_cashflow = go.Figure()
    fig_cashflow.add_trace(go.Bar(
        x=df_simulation['Année'],
        y=df_simulation['Cash-flow'],
        name='Cash-flow annuel',
        marker_color=['green' if x > 0 else 'red' for x in df_simulation['Cash-flow']],
        text=df_simulation['Cash-flow'].apply(lambda x: f'{x:,.0f}€'),
        textposition='auto'
    ))
    fig_cashflow.update_layout(
        title="Évolution du cash-flow annuel",
        xaxis_title="Année",
        yaxis_title="Cash-flow (€)",
        hovermode='x',
        height=400
    )
    st.plotly_chart(fig_cashflow, use_container_width=True)
    
    # Cash-flow cumulé
    df_simulation['Cash-flow cumulé'] = df_simulation['Cash-flow'].cumsum()
    fig_cumul = go.Figure()
    fig_cumul.add_trace(go.Scatter(
        x=df_simulation['Année'],
        y=df_simulation['Cash-flow cumulé'],
        mode='lines+markers',
        name='Cash-flow cumulé',
        line=dict(width=3),
        marker=dict(size=8)
    ))
    fig_cumul.update_layout(
        title="Cash-flow cumulé",
        xaxis_title="Année",
        yaxis_title="Cash-flow cumulé (€)",
        hovermode='x',
        height=400
    )
    st.plotly_chart(fig_cumul, use_container_width=True)

with tab2:
    # Évolution du patrimoine
    df_simulation['Patrimoine net'] = df_simulation['Valeur du bien'] - df_simulation['Solde emprunt']
    
    fig_patrimoine = go.Figure()
    fig_patrimoine.add_trace(go.Scatter(
        x=df_simulation['Année'],
        y=df_simulation['Valeur du bien'],
        mode='lines',
        name='Valeur du bien',
        line=dict(width=3, color='blue')
    ))
    fig_patrimoine.add_trace(go.Scatter(
        x=df_simulation['Année'],
        y=df_simulation['Solde emprunt'],
        mode='lines',
        name='Solde emprunt',
        line=dict(width=3, color='red')
    ))
    fig_patrimoine.add_trace(go.Scatter(
        x=df_simulation['Année'],
        y=df_simulation['Patrimoine net'],
        mode='lines',
        name='Patrimoine net',
        line=dict(width=3, color='green'),
        fill='tonexty'
    ))
    fig_patrimoine.update_layout(
        title="Évolution du patrimoine",
        xaxis_title="Année",
        yaxis_title="Montant (€)",
        hovermode='x',
        height=500
    )
    st.plotly_chart(fig_patrimoine, use_container_width=True)

with tab3:
    # Graphique de composition des flux
    fig_composition = go.Figure()
    
    # Revenus
    fig_composition.add_trace(go.Bar(
        x=df_simulation['Année'],
        y=df_simulation['Loyer net'],
        name='Loyer net',
        marker_color='green'
    ))
    
    # Charges
    fig_composition.add_trace(go.Bar(
        x=df_simulation['Année'],
        y=-df_simulation['Charges'],
        name='Charges',
        marker_color='orange'
    ))
    
    # Crédit
    fig_composition.add_trace(go.Bar(
        x=df_simulation['Année'],
        y=-df_simulation['Crédit'],
        name='Crédit',
        marker_color='red'
    ))
    
    # Impôts
    fig_composition.add_trace(go.Bar(
        x=df_simulation['Année'],
        y=-df_simulation['Impôts'],
        name='Impôts',
        marker_color='purple'
    ))
    
    fig_composition.update_layout(
        title="Composition des flux financiers",
        xaxis_title="Année",
        yaxis_title="Montant (€)",
        barmode='relative',
        hovermode='x',
        height=500
    )
    st.plotly_chart(fig_composition, use_container_width=True)

with tab4:
    st.dataframe(
        df_simulation.style.format({
            'Loyer net': '{:,.0f} €',
            'Charges': '{:,.0f} €',
            'Intérêts': '{:,.0f} €',
            'Capital remboursé': '{:,.0f} €',
            'Crédit': '{:,.0f} €',
            'Impôts': '{:,.0f} €',
            'Cash-flow': '{:,.0f} €',
            'Effort épargne': '{:,.0f} €',
            'Valeur du bien': '{:,.0f} €',
            'Solde emprunt': '{:,.0f} €',
            'Plus-value latente': '{:,.0f} €'
        }),
        use_container_width=True,
        height=400
    )

# Synthèse finale
st.markdown("---")
st.header("📋 Synthèse de l'investissement")

col_synth1, col_synth2 = st.columns(2)

with col_synth1:
    st.subheader("✅ Points positifs")
    points_positifs = []
    
    if rendement_brut > 5:
        points_positifs.append(f"• Rendement brut attractif : {rendement_brut:.2f}%")
    if cashflow_mensuel_an1 > 0:
        points_positifs.append(f"• Cash-flow positif dès la première année : {cashflow_mensuel_an1:.0f} €/mois")
    if tri > 8:
        points_positifs.append(f"• TRI excellent : {tri:.2f}% (> 8%)")
    if gain_patrimonial > 0:
        points_positifs.append(f"• Gain patrimonial : {gain_patrimonial:,.0f} € sur {duree_simulation} ans")
    if taux_effort < 20 and revenu_mensuel_investisseur > 0:
        points_positifs.append(f"• Taux d'effort faible : {taux_effort:.1f}%")
    if capacite_autofinancement > 80:
        points_positifs.append(f"• Excellente capacité d'autofinancement : {capacite_autofinancement:.0f}%")
    
    for point in points_positifs:
        st.success(point)

with col_synth2:
    st.subheader("⚠️ Points d'attention")
    points_attention = []
    
    if rendement_brut < 3:
        points_attention.append(f"• Rendement brut faible : {rendement_brut:.2f}%")
    if cashflow_mensuel_an1 < -500:
        points_attention.append(f"• Cash-flow très négatif : {cashflow_mensuel_an1:.0f} €/mois")
    if taux_vacance > 10:
        points_attention.append(f"• Taux de vacance élevé : {taux_vacance}%")
    if apport / cout_total < 0.1:
        points_attention.append(f"• Apport faible : {apport/cout_total*100:.1f}% du coût total")
    if tri < 3:
        points_attention.append(f"• TRI faible : {tri:.2f}% (< 3%)")
    if taux_effort > 33 and revenu_mensuel_investisseur > 0:
        points_attention.append(f"• Taux d'effort élevé : {taux_effort:.1f}% (> 33%)")
    
    for point in points_attention:
        st.warning(point)

# Footer avec explication des indicateurs
st.markdown("---")
st.expander("📚 Comprendre les indicateurs").markdown("""
### 🧮 Indicateurs de base
- **Rendement brut** : Rapport entre loyers et prix total (comparaison rapide)
- **Rendement net** : Intègre les charges non récupérables
- **Rendement net-net** : Après impôts et toutes charges
- **Cap Rate** : Rentabilité intrinsèque du bien (hors financement)

### 💸 Indicateurs de trésorerie
- **Cash-flow** : Différence entre revenus et dépenses
- **Effort d'épargne** : Montant à ajouter si cash-flow négatif
- **Taux d'effort** : Part du revenu personnel consacrée au projet
- **Capacité d'autofinancement** : % des dépenses couvertes par les loyers

### 🏦 Indicateurs sur capital investi
- **ROI (Cash-on-Cash)** : Rendement de votre apport personnel
- **ROI ajusté** : Inclut l'effort d'épargne dans le calcul
- **Rendement global** : Inclut capital remboursé et plus-value

### 📈 Indicateurs dynamiques
- **TRI** : Taux de rendement interne (comparable aux placements financiers)
- **TRI leveraged** : TRI calculé uniquement sur votre argent investi
""")

st.caption("💡 **Note**: Cette simulation est indicative. Consultez un conseiller en gestion de patrimoine pour une analyse personnalisée.")
st.caption("📊 Les calculs sont simplifiés et ne prennent pas en compte tous les aspects fiscaux et financiers.")