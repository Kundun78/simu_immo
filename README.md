# 🏠 Simulateur d'Investissement Immobilier

## Description
Application Streamlit complète pour analyser la rentabilité d'un investissement immobilier locatif.

## Fonctionnalités principales

### 💰 Paramètres financiers
- **Prix d'achat** : Hors frais de notaire
- **Frais de notaire** : Calculés automatiquement (8% ancien, 3% neuf)
- **Travaux** : Coût des rénovations
- **Financement** : Apport, taux d'emprunt, durée du crédit
- **Mensualité** : Calculée automatiquement

### 🏘️ Revenus et charges
- **Loyer mensuel** avec taux de vacance locative
- **Charges annuelles** :
  - Charges de copropriété
  - Taxe foncière (augmentation automatique de 2% par an)
  - Assurance PNO
  - Frais de gestion locative
  - Provision pour travaux

### 📊 Analyses disponibles
1. **Indicateurs clés** :
   - Rendement brut et net
   - Cash-flow mensuel et annuel
   - Cash-flow cumulé

2. **Simulations dynamiques** :
   - Évolution sur 1 à 30 ans
   - Impact de l'inflation sur les loyers
   - Évolution de la valeur du bien
   - Progression du patrimoine net

3. **Régimes fiscaux** :
   - Micro-foncier (30% d'abattement)
   - Réel
   - LMNP réel

4. **Analyse de sensibilité** :
   - Impact du taux de vacance
   - Impact de la variation du loyer

## Installation

1. Installer Python (version 3.8 ou supérieure)

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

Lancer l'application :
```bash
streamlit run investissement_immobilier.py
```

L'application s'ouvrira automatiquement dans votre navigateur.

## Guide d'utilisation

### Étape 1 : Paramètres de base
- Entrez le prix d'achat du bien
- Indiquez s'il s'agit d'un bien ancien ou neuf
- Précisez le montant des travaux éventuels

### Étape 2 : Financement
- Renseignez votre apport personnel
- Ajustez le taux et la durée du crédit

### Étape 3 : Revenus locatifs
- Indiquez le loyer mensuel prévu
- Estimez le taux de vacance locative (5% par défaut)

### Étape 4 : Charges
- Remplissez les différentes charges annuelles
- N'oubliez pas la provision pour travaux

### Étape 5 : Paramètres avancés
- Choisissez votre régime fiscal
- Indiquez votre TMI (Tranche Marginale d'Imposition)
- Ajustez les hypothèses d'évolution (loyers, prix du bien)

### Étape 6 : Analyse des résultats
- Consultez les KPIs principaux
- Explorez les graphiques interactifs
- Analysez l'évolution sur la durée choisie
- Testez différents scénarios avec l'analyse de sensibilité

## Points importants

⚠️ **Attention** : Cette simulation est indicative et simplifiée. Pour une analyse complète :
- Consultez un conseiller en gestion de patrimoine
- Vérifiez les aspects fiscaux avec votre comptable
- Prenez en compte les spécificités locales (zones tendues, dispositifs fiscaux)

## Améliorations possibles
- Ajout de dispositifs fiscaux spécifiques (Pinel, Denormandie, etc.)
- Export des résultats en PDF
- Comparaison de plusieurs projets
- Calcul du TRI (Taux de Rendement Interne)
- Simulation de la revente
