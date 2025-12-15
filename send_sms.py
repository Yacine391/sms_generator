#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'envoi automatique de SMS via Google Messages pour Web
Auteur: Yacine
Date: 2025-12-15
"""

import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ============================================================================
# ======================== CONFIGURATION UTILISATEUR =========================
# ============================================================================

# Liste des numéros de téléphone à qui envoyer le SMS
# Format: Liste Python avec les numéros entre guillemets
LISTE_NUMEROS = [
    "0612345678",
    "0698765432",
    "0787654321"
]

# Message à envoyer (identique pour tous les numéros)
MESSAGE = """Bonjour, c'est Yacine.
Ceci est un message de test envoyé automatiquement."""

# Chemin vers le profil Chrome (pour ne pas scanner le QR code à chaque fois)
# 
# COMMENT TROUVER LE CHEMIN DU PROFIL CHROME :
# 
# Sur Windows:
#   - Ouvrir Chrome et taper dans la barre d'adresse: chrome://version
#   - Chercher la ligne "Chemin du profil" (Profile Path)
#   - Copier tout sauf le dernier dossier (généralement "Default" ou "Profile 1")
#   - Exemple: C:\Users\VotreNom\AppData\Local\Google\Chrome\User Data
#
# Sur Linux:
#   - Le chemin est généralement: /home/votre_nom/.config/google-chrome
#   - Ou taper dans Chrome: chrome://version et regarder "Profile Path"
#
# Sur Mac:
#   - Le chemin est généralement: /Users/votre_nom/Library/Application Support/Google/Chrome
#
# IMPORTANT: Utilisez le double backslash "\\" sur Windows ou raw string r"..." 
# Exemple Windows: r"C:\Users\Yacine\AppData\Local\Google\Chrome\User Data"
# Exemple Linux: "/home/yacine/.config/google-chrome"

CHROME_PROFILE_PATH = "/home/yacine/.config/google-chrome"  # 👈 À MODIFIER

# Nom du profil Chrome à utiliser (généralement "Default" ou "Profile 1")
PROFILE_DIRECTORY = "Profile 1"  # 👈 À MODIFIER si vous utilisez un autre profil

# Pause aléatoire entre chaque envoi (en secondes)
PAUSE_MIN = 60   # 1 minute minimum
PAUSE_MAX = 180  # 3 minutes maximum

# ============================================================================
# ========================== FIN DE LA CONFIGURATION =========================
# ============================================================================


def initialiser_navigateur():
    """
    Initialise le navigateur Chrome avec le profil utilisateur existant
    """
    print("🔧 Initialisation du navigateur Chrome...")
    
    chrome_options = Options()
    
    # Utiliser le profil Chrome existant (pour éviter le QR code)
    chrome_options.add_argument(f"user-data-dir={CHROME_PROFILE_PATH}")
    chrome_options.add_argument(f"profile-directory={PROFILE_DIRECTORY}")
    
    # Options supplémentaires pour éviter les détections
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Initialiser le driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Maximiser la fenêtre
    driver.maximize_window()
    
    print("✅ Navigateur initialisé avec succès!")
    return driver


def ouvrir_google_messages(driver):
    """
    Ouvre Google Messages pour Web
    """
    print("🌐 Ouverture de Google Messages pour Web...")
    driver.get("https://messages.google.com/web/conversations")
    
    # Attendre que la page se charge
    time.sleep(5)
    
    print("✅ Google Messages ouvert!")


def demarrer_nouvelle_conversation(driver):
    """
    Clique sur le bouton pour démarrer une nouvelle conversation
    """
    try:
        # Attendre et cliquer sur le bouton "Démarrer une discussion"
        # Le bouton peut avoir différents sélecteurs selon la version
        wait = WebDriverWait(driver, 10)
        
        # Essayer plusieurs sélecteurs possibles
        selectors = [
            "//button[@aria-label='Démarrer une discussion']",
            "//button[contains(@aria-label, 'Start chat')]",
            "//a[@aria-label='Démarrer une discussion']",
            "//a[contains(@aria-label, 'Start chat')]",
            "//button[contains(., 'Démarrer')]",
            "//*[@data-e2e-start-chat-button]"
        ]
        
        bouton_trouve = False
        for selector in selectors:
            try:
                bouton = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                bouton.click()
                bouton_trouve = True
                break
            except:
                continue
        
        if not bouton_trouve:
            print("⚠️ Bouton 'Démarrer une discussion' non trouvé, recherche alternative...")
            # Essayer de trouver un lien ou bouton avec l'icône de composition
            bouton = driver.find_element(By.CSS_SELECTOR, "a[href*='new'], button[aria-label*='compose']")
            bouton.click()
        
        time.sleep(2)
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'ouverture d'une nouvelle conversation: {e}")
        return False


def inserer_numero(driver, numero):
    """
    Insère le numéro de téléphone dans le champ de recherche
    """
    try:
        # Attendre que le champ de saisie soit disponible
        wait = WebDriverWait(driver, 10)
        
        # Essayer différents sélecteurs pour le champ de numéro
        selectors = [
            "//input[@placeholder='Saisir un nom, un numéro de téléphone ou une adresse e-mail']",
            "//input[@type='tel']",
            "//input[contains(@placeholder, 'nom')]",
            "//input[contains(@placeholder, 'phone')]",
            "//input[@aria-label='À']"
        ]
        
        champ_trouve = False
        for selector in selectors:
            try:
                champ_numero = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
                champ_numero.clear()
                champ_numero.send_keys(numero)
                champ_trouve = True
                break
            except:
                continue
        
        if not champ_trouve:
            print("⚠️ Champ de numéro non trouvé avec les sélecteurs habituels")
            return False
        
        time.sleep(2)
        
        # Appuyer sur Entrée pour valider
        champ_numero.send_keys(Keys.RETURN)
        time.sleep(2)
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'insertion du numéro: {e}")
        return False


def inserer_message(driver, message):
    """
    Insère le message dans le champ de texte
    """
    try:
        # Attendre que le champ de message soit disponible
        wait = WebDriverWait(driver, 10)
        
        # Essayer différents sélecteurs pour le champ de message
        selectors = [
            "//textarea[@placeholder='Saisir un message']",
            "//textarea[contains(@placeholder, 'message')]",
            "//textarea[@aria-label='Saisir un message']",
            "//div[@contenteditable='true']"
        ]
        
        champ_trouve = False
        for selector in selectors:
            try:
                champ_message = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
                champ_message.clear()
                champ_message.send_keys(message)
                champ_trouve = True
                break
            except:
                continue
        
        if not champ_trouve:
            print("⚠️ Champ de message non trouvé avec les sélecteurs habituels")
            return False
        
        time.sleep(1)
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'insertion du message: {e}")
        return False


def envoyer_message(driver):
    """
    Clique sur le bouton Envoyer ou simule la touche Entrée
    """
    try:
        # Essayer de trouver le bouton Envoyer
        wait = WebDriverWait(driver, 5)
        
        selectors = [
            "//button[@aria-label='Envoyer le message']",
            "//button[contains(@aria-label, 'Send')]",
            "//button[contains(@aria-label, 'Envoyer')]",
            "//button[@data-e2e-send-button]"
        ]
        
        bouton_trouve = False
        for selector in selectors:
            try:
                bouton_envoyer = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                bouton_envoyer.click()
                bouton_trouve = True
                break
            except:
                continue
        
        if not bouton_trouve:
            # Si le bouton n'est pas trouvé, essayer d'envoyer avec Entrée
            print("⚠️ Bouton Envoyer non trouvé, utilisation de la touche Entrée...")
            champ_message = driver.find_element(By.XPATH, "//textarea")
            champ_message.send_keys(Keys.RETURN)
        
        time.sleep(2)
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi du message: {e}")
        return False


def envoyer_sms_a_numero(driver, numero, message):
    """
    Fonction principale pour envoyer un SMS à un numéro
    """
    print(f"\n📱 Traitement du numéro: {numero}")
    
    try:
        # Étape 1: Démarrer une nouvelle conversation
        if not demarrer_nouvelle_conversation(driver):
            return False
        
        # Étape 2: Insérer le numéro
        if not inserer_numero(driver, numero):
            return False
        
        # Étape 3: Insérer le message
        if not inserer_message(driver, message):
            return False
        
        # Étape 4: Envoyer le message
        if not envoyer_message(driver):
            return False
        
        print(f"✅ Message envoyé avec succès au {numero}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi au {numero}: {e}")
        return False


def pause_aleatoire():
    """
    Fait une pause aléatoire entre PAUSE_MIN et PAUSE_MAX secondes
    pour imiter un comportement humain
    """
    duree = random.randint(PAUSE_MIN, PAUSE_MAX)
    print(f"⏸️  Pause de sécurité: {duree} secondes ({duree//60} min {duree%60} sec)...")
    
    # Afficher un compte à rebours
    for i in range(duree, 0, -10):
        if i <= 10:
            print(f"   {i} secondes restantes...")
            time.sleep(i)
            break
        else:
            print(f"   {i} secondes restantes...")
            time.sleep(10)


def main():
    """
    Fonction principale du script
    """
    print("=" * 70)
    print("🚀 SCRIPT D'ENVOI AUTOMATIQUE DE SMS VIA GOOGLE MESSAGES")
    print("=" * 70)
    print(f"\n📋 Nombre de numéros à traiter: {len(LISTE_NUMEROS)}")
    print(f"💬 Message à envoyer:\n{MESSAGE}\n")
    
    # Validation basique
    if not LISTE_NUMEROS:
        print("❌ Erreur: La liste de numéros est vide!")
        return
    
    if not MESSAGE.strip():
        print("❌ Erreur: Le message est vide!")
        return
    
    driver = None
    
    try:
        # Initialiser le navigateur
        driver = initialiser_navigateur()
        
        # Ouvrir Google Messages
        ouvrir_google_messages(driver)
        
        # Attendre que l'utilisateur confirme que tout est OK
        print("\n⚠️  IMPORTANT: Assurez-vous que Google Messages est bien connecté!")
        print("   (Si le QR code s'affiche, scannez-le avec votre téléphone)")
        input("   Appuyez sur ENTRÉE pour commencer l'envoi des SMS...")
        
        # Statistiques
        succes = 0
        echecs = 0
        
        # Boucle d'envoi
        for index, numero in enumerate(LISTE_NUMEROS, 1):
            print(f"\n{'='*70}")
            print(f"📨 Envoi {index}/{len(LISTE_NUMEROS)}")
            print(f"{'='*70}")
            
            # Envoyer le SMS
            if envoyer_sms_a_numero(driver, numero, MESSAGE):
                succes += 1
            else:
                echecs += 1
                print(f"⚠️  Le message n'a pas pu être envoyé au {numero}, on continue...")
            
            # Pause de sécurité entre chaque envoi (sauf pour le dernier)
            if index < len(LISTE_NUMEROS):
                pause_aleatoire()
        
        # Résumé final
        print("\n" + "=" * 70)
        print("📊 RÉSUMÉ DE L'ENVOI")
        print("=" * 70)
        print(f"✅ Succès: {succes}/{len(LISTE_NUMEROS)}")
        print(f"❌ Échecs: {echecs}/{len(LISTE_NUMEROS)}")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Erreur critique: {e}")
        
    finally:
        # Fermer le navigateur
        if driver:
            print("\n🔒 Fermeture du navigateur dans 5 secondes...")
            time.sleep(5)
            driver.quit()
            print("✅ Navigateur fermé!")


if __name__ == "__main__":
    main()

