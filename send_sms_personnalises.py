#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'envoi automatique de SMS PERSONNALISÉS via Google Messages pour Web
Version avancée avec messages différents par contact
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

# Dictionnaire avec numéro => message personnalisé
# Cette version permet d'envoyer des messages différents à chaque contact
CONTACTS_PERSONNALISES = {
    "0612345678": "Bonjour Jean, j'espère que tu vas bien. À bientôt!",
    "0698765432": "Salut Marie, merci pour ton aide la dernière fois. Bises!",
    "0787654321": "Hey Paul, on se voit toujours samedi? Confirme-moi. Merci!"
}

# Chemin vers le profil Chrome (voir README.md pour les instructions)
CHROME_PROFILE_PATH = "/home/yacine/.config/google-chrome"  # 👈 À MODIFIER
PROFILE_DIRECTORY = "Profile 1"  # 👈 À MODIFIER si nécessaire

# Pause aléatoire entre chaque envoi (en secondes)
PAUSE_MIN = 60   # 1 minute minimum
PAUSE_MAX = 180  # 3 minutes maximum

# ============================================================================
# ========================== FIN DE LA CONFIGURATION =========================
# ============================================================================


def initialiser_navigateur():
    """Initialise le navigateur Chrome avec le profil utilisateur existant"""
    print("🔧 Initialisation du navigateur Chrome...")
    
    chrome_options = Options()
    chrome_options.add_argument(f"user-data-dir={CHROME_PROFILE_PATH}")
    chrome_options.add_argument(f"profile-directory={PROFILE_DIRECTORY}")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    
    print("✅ Navigateur initialisé avec succès!")
    return driver


def ouvrir_google_messages(driver):
    """Ouvre Google Messages pour Web"""
    print("🌐 Ouverture de Google Messages pour Web...")
    driver.get("https://messages.google.com/web/conversations")
    time.sleep(5)
    print("✅ Google Messages ouvert!")


def demarrer_nouvelle_conversation(driver):
    """Clique sur le bouton pour démarrer une nouvelle conversation"""
    try:
        wait = WebDriverWait(driver, 10)
        selectors = [
            "//button[@aria-label='Démarrer une discussion']",
            "//button[contains(@aria-label, 'Start chat')]",
            "//a[@aria-label='Démarrer une discussion']",
            "//a[contains(@aria-label, 'Start chat')]",
            "//button[contains(., 'Démarrer')]",
            "//*[@data-e2e-start-chat-button]"
        ]
        
        for selector in selectors:
            try:
                bouton = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                bouton.click()
                time.sleep(2)
                return True
            except:
                continue
        
        print("⚠️ Bouton 'Démarrer une discussion' non trouvé")
        bouton = driver.find_element(By.CSS_SELECTOR, "a[href*='new'], button[aria-label*='compose']")
        bouton.click()
        time.sleep(2)
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'ouverture d'une nouvelle conversation: {e}")
        return False


def inserer_numero(driver, numero):
    """Insère le numéro de téléphone dans le champ de recherche"""
    try:
        wait = WebDriverWait(driver, 10)
        selectors = [
            "//input[@placeholder='Saisir un nom, un numéro de téléphone ou une adresse e-mail']",
            "//input[@type='tel']",
            "//input[contains(@placeholder, 'nom')]",
            "//input[contains(@placeholder, 'phone')]",
            "//input[@aria-label='À']"
        ]
        
        for selector in selectors:
            try:
                champ_numero = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
                champ_numero.clear()
                champ_numero.send_keys(numero)
                time.sleep(2)
                champ_numero.send_keys(Keys.RETURN)
                time.sleep(2)
                return True
            except:
                continue
        
        print("⚠️ Champ de numéro non trouvé")
        return False
        
    except Exception as e:
        print(f"❌ Erreur lors de l'insertion du numéro: {e}")
        return False


def inserer_message(driver, message):
    """Insère le message dans le champ de texte"""
    try:
        wait = WebDriverWait(driver, 10)
        selectors = [
            "//textarea[@placeholder='Saisir un message']",
            "//textarea[contains(@placeholder, 'message')]",
            "//textarea[@aria-label='Saisir un message']",
            "//div[@contenteditable='true']"
        ]
        
        for selector in selectors:
            try:
                champ_message = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
                champ_message.clear()
                champ_message.send_keys(message)
                time.sleep(1)
                return True
            except:
                continue
        
        print("⚠️ Champ de message non trouvé")
        return False
        
    except Exception as e:
        print(f"❌ Erreur lors de l'insertion du message: {e}")
        return False


def envoyer_message(driver):
    """Clique sur le bouton Envoyer ou simule la touche Entrée"""
    try:
        wait = WebDriverWait(driver, 5)
        selectors = [
            "//button[@aria-label='Envoyer le message']",
            "//button[contains(@aria-label, 'Send')]",
            "//button[contains(@aria-label, 'Envoyer')]",
            "//button[@data-e2e-send-button]"
        ]
        
        for selector in selectors:
            try:
                bouton_envoyer = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                bouton_envoyer.click()
                time.sleep(2)
                return True
            except:
                continue
        
        print("⚠️ Bouton Envoyer non trouvé, utilisation de la touche Entrée...")
        champ_message = driver.find_element(By.XPATH, "//textarea")
        champ_message.send_keys(Keys.RETURN)
        time.sleep(2)
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi du message: {e}")
        return False


def envoyer_sms_personnalise(driver, numero, message):
    """Fonction principale pour envoyer un SMS personnalisé à un numéro"""
    print(f"\n📱 Traitement du numéro: {numero}")
    print(f"💬 Message: {message[:50]}{'...' if len(message) > 50 else ''}")
    
    try:
        if not demarrer_nouvelle_conversation(driver):
            return False
        
        if not inserer_numero(driver, numero):
            return False
        
        if not inserer_message(driver, message):
            return False
        
        if not envoyer_message(driver):
            return False
        
        print(f"✅ Message personnalisé envoyé avec succès au {numero}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi au {numero}: {e}")
        return False


def pause_aleatoire():
    """Fait une pause aléatoire pour imiter un comportement humain"""
    duree = random.randint(PAUSE_MIN, PAUSE_MAX)
    print(f"⏸️  Pause de sécurité: {duree} secondes ({duree//60} min {duree%60} sec)...")
    
    for i in range(duree, 0, -10):
        if i <= 10:
            print(f"   {i} secondes restantes...")
            time.sleep(i)
            break
        else:
            print(f"   {i} secondes restantes...")
            time.sleep(10)


def main():
    """Fonction principale du script"""
    print("=" * 70)
    print("🚀 SCRIPT D'ENVOI AUTOMATIQUE DE SMS PERSONNALISÉS")
    print("=" * 70)
    print(f"\n📋 Nombre de contacts à traiter: {len(CONTACTS_PERSONNALISES)}")
    
    # Validation
    if not CONTACTS_PERSONNALISES:
        print("❌ Erreur: Le dictionnaire de contacts est vide!")
        return
    
    driver = None
    
    try:
        # Initialiser le navigateur
        driver = initialiser_navigateur()
        ouvrir_google_messages(driver)
        
        print("\n⚠️  IMPORTANT: Assurez-vous que Google Messages est bien connecté!")
        input("   Appuyez sur ENTRÉE pour commencer l'envoi des SMS...")
        
        # Statistiques
        succes = 0
        echecs = 0
        
        # Boucle d'envoi avec messages personnalisés
        for index, (numero, message) in enumerate(CONTACTS_PERSONNALISES.items(), 1):
            print(f"\n{'='*70}")
            print(f"📨 Envoi {index}/{len(CONTACTS_PERSONNALISES)}")
            print(f"{'='*70}")
            
            if envoyer_sms_personnalise(driver, numero, message):
                succes += 1
            else:
                echecs += 1
                print(f"⚠️  Le message n'a pas pu être envoyé au {numero}, on continue...")
            
            # Pause entre chaque envoi (sauf pour le dernier)
            if index < len(CONTACTS_PERSONNALISES):
                pause_aleatoire()
        
        # Résumé final
        print("\n" + "=" * 70)
        print("📊 RÉSUMÉ DE L'ENVOI")
        print("=" * 70)
        print(f"✅ Succès: {succes}/{len(CONTACTS_PERSONNALISES)}")
        print(f"❌ Échecs: {echecs}/{len(CONTACTS_PERSONNALISES)}")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Erreur critique: {e}")
        
    finally:
        if driver:
            print("\n🔒 Fermeture du navigateur dans 5 secondes...")
            time.sleep(5)
            driver.quit()
            print("✅ Navigateur fermé!")


if __name__ == "__main__":
    main()

