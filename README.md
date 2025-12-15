# 📱 Script d'Envoi Automatique de SMS via Google Messages

Script Python pour automatiser l'envoi de SMS via Google Messages pour Web en utilisant Selenium.

## 🚀 Installation

### Étape 1: Créer un environnement virtuel (Linux/Mac)

**Sur Linux/Mac** (pour éviter l'erreur "externally-managed-environment") :

```bash
# Créer l'environnement virtuel
python3 -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate

# Installer les dépendances
pip install selenium webdriver-manager
```

**Sur Windows** :

```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
venv\Scripts\activate

# Installer les dépendances
pip install selenium webdriver-manager
```

Ou utilisez le fichier requirements.txt :

```bash
pip install -r requirements.txt
```

### Étape 2: Vérifier que Chrome est installé

Le script utilise Google Chrome. Assurez-vous qu'il est installé sur votre système :
- **Windows/Mac**: Téléchargez depuis [https://www.google.com/chrome/](https://www.google.com/chrome/)
- **Linux**: 
  ```bash
  sudo apt install google-chrome-stable
  ```

## ⚙️ Configuration

### 1. Trouver le chemin du profil Chrome

Pour éviter de scanner le QR code à chaque fois, le script utilise votre profil Chrome existant.

**Comment trouver le chemin du profil :**

1. Ouvrez Google Chrome
2. Dans la barre d'adresse, tapez : `chrome://version`
3. Cherchez la ligne **"Chemin du profil"** (Profile Path)
4. Copiez le chemin **sans le dernier dossier** (généralement "Default" ou "Profile 1")

**Exemples de chemins :**
- **Windows**: `C:\Users\YourName\AppData\Local\Google\Chrome\User Data`
- **Linux**: `/home/username/.config/google-chrome`
- **Mac**: `/Users/username/Library/Application Support/Google/Chrome`

### 2. Modifier le script `send_sms.py`

Ouvrez le fichier `send_sms.py` et modifiez la section **CONFIGURATION** :

```python
# Liste des numéros de téléphone
LISTE_NUMEROS = [
    "0612345678",
    "0698765432",
    "0787654321"
]

# Message à envoyer
MESSAGE = """Bonjour, c'est Yacine.
Ceci est un message de test."""

# Chemin vers le profil Chrome (voir instructions ci-dessus)
CHROME_PROFILE_PATH = "/home/yacine/.config/google-chrome"  # 👈 À MODIFIER

# Nom du profil (généralement "Default")
PROFILE_DIRECTORY = "Default"  # 👈 À MODIFIER si nécessaire
```

### 3. Connecter Google Messages

**Avant la première utilisation :**

1. Ouvrez Chrome avec votre profil habituel
2. Allez sur [https://messages.google.com/web/](https://messages.google.com/web/)
3. Scannez le QR code avec votre téléphone (Google Messages app)
4. Cochez "Se souvenir de cet ordinateur"

Une fois connecté, vous n'aurez plus besoin de scanner le QR code.

## 🎯 Utilisation

### Lancer le script

**Sur Linux/Mac** :

```bash
# Activer l'environnement virtuel (à faire à chaque nouvelle session terminal)
source venv/bin/activate

# Lancer le script
python send_sms.py
```

**Ou utilisez le script de lancement automatique** :

```bash
./run.sh
```

**Sur Windows** :

```bash
# Activer l'environnement virtuel
venv\Scripts\activate

# Lancer le script
python send_sms.py
```

### Déroulement

1. Le script ouvre Chrome avec votre profil
2. Il navigue vers Google Messages
3. Il vous demande de confirmer que tout est OK (appuyez sur ENTRÉE)
4. Il envoie les SMS un par un avec une pause aléatoire de 1-3 minutes entre chaque

### Exemple de sortie

```
======================================================================
🚀 SCRIPT D'ENVOI AUTOMATIQUE DE SMS VIA GOOGLE MESSAGES
======================================================================

📋 Nombre de numéros à traiter: 3
💬 Message à envoyer:
Bonjour, c'est Yacine.
Ceci est un message de test.

🔧 Initialisation du navigateur Chrome...
✅ Navigateur initialisé avec succès!
🌐 Ouverture de Google Messages pour Web...
✅ Google Messages ouvert!

⚠️  IMPORTANT: Assurez-vous que Google Messages est bien connecté!
   Appuyez sur ENTRÉE pour commencer l'envoi des SMS...

======================================================================
📨 Envoi 1/3
======================================================================

📱 Traitement du numéro: 0612345678
✅ Message envoyé avec succès au 0612345678
⏸️  Pause de sécurité: 127 secondes (2 min 7 sec)...

======================================================================
📊 RÉSUMÉ DE L'ENVOI
======================================================================
✅ Succès: 3/3
❌ Échecs: 0/3
======================================================================
```

## 🔒 Sécurité

### Pause entre les envois

Le script inclut une **pause aléatoire de 1 à 3 minutes** entre chaque SMS pour :
- Imiter un comportement humain
- Éviter d'être bloqué par l'opérateur
- Respecter les limites d'envoi

### Gestion d'erreurs

- Si un numéro est invalide, le script continue avec les suivants
- Tous les envois et erreurs sont loggés dans la console
- Un résumé final affiche le nombre de succès et d'échecs

## 🛠️ Personnalisation

### Modifier la durée des pauses

Dans le fichier `send_sms.py`, ajustez ces variables :

```python
PAUSE_MIN = 60   # Pause minimum en secondes (1 minute)
PAUSE_MAX = 180  # Pause maximum en secondes (3 minutes)
```

### Envoyer des messages personnalisés

Pour envoyer des messages différents à chaque personne, vous pouvez modifier le code pour utiliser un dictionnaire :

```python
CONTACTS = {
    "0612345678": "Bonjour Jean, ...",
    "0698765432": "Salut Marie, ...",
}
```

## ⚠️ Avertissements

- **Respectez la vie privée** : N'envoyez des messages qu'aux personnes qui ont consenti
- **Limites opérateur** : Les opérateurs peuvent limiter le nombre de SMS envoyés par heure
- **Conditions d'utilisation** : Assurez-vous de respecter les conditions d'utilisation de Google Messages
- **Responsabilité** : Utilisez ce script de manière responsable et légale

## 🐛 Dépannage

### Le QR code s'affiche à chaque fois

→ Vérifiez que le `CHROME_PROFILE_PATH` est correct et que vous avez coché "Se souvenir de cet ordinateur"

### Le script ne trouve pas les boutons

→ Google Messages peut changer son interface. Le script essaie plusieurs sélecteurs, mais vous devrez peut-être les adapter.

### Erreur "chromedriver not found"

→ Le package `webdriver-manager` devrait l'installer automatiquement. Si ça ne marche pas :
```bash
pip install --upgrade webdriver-manager
```

### Le navigateur se ferme immédiatement

→ Vérifiez que Chrome n'est pas déjà ouvert avec le même profil

## 📝 Licence

Ce script est fourni à titre éducatif. Utilisez-le de manière responsable.

---

**Auteur**: Yacine  
**Date**: 15 décembre 2025

