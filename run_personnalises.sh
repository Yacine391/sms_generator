#!/bin/bash
# Script de lancement automatique pour send_sms_personnalises.py
# Active l'environnement virtuel et lance le script

# Couleurs pour l'affichage
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Lancement du script d'envoi de SMS personnalisés...${NC}"

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo -e "${GREEN}📦 Création de l'environnement virtuel...${NC}"
    python3 -m venv venv
    source venv/bin/activate
    echo -e "${GREEN}📥 Installation des dépendances...${NC}"
    pip install -q selenium webdriver-manager
else
    source venv/bin/activate
fi

# Lancer le script
echo -e "${GREEN}▶️  Démarrage du script...${NC}"
python send_sms_personnalises.py

# Désactiver l'environnement virtuel
deactivate

