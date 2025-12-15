# 📱 Guide Rapide - Envoi de SMS Automatique

## ✅ Installation terminée !

Les dépendances sont déjà installées. Vous êtes prêt à utiliser le script !

---

## 🎯 Utilisation en 3 étapes

### Étape 1 : Trouver le chemin de votre profil Chrome

1. Ouvrez Chrome
2. Tapez dans la barre d'adresse : `chrome://version`
3. Copiez le **"Chemin du profil"** sans le dernier dossier

**Exemple sur votre système Linux** :
```
/home/yacine/.config/google-chrome
```

### Étape 2 : Configurer le script

Ouvrez le fichier `send_sms.py` et modifiez ces 3 variables (ligne ~35-60) :

```python
# 👇 Vos numéros
LISTE_NUMEROS = [
    "0612345678",
    "0698765432",
]

# 👇 Votre message
MESSAGE = """Bonjour, c'est Yacine.
Ceci est un message de test."""

# 👇 Chemin du profil Chrome
CHROME_PROFILE_PATH = "/home/yacine/.config/google-chrome"
```

### Étape 3 : Lancer le script

**Méthode 1 - Script automatique (recommandé)** :
```bash
./run.sh
```

**Méthode 2 - Manuel** :
```bash
source venv/bin/activate
python send_sms.py
```

---

## 🔧 Première utilisation

La **première fois** que vous lancez le script :

1. Le script ouvre Chrome
2. Va sur Google Messages
3. **Si QR code affiché** : Scannez-le avec votre téléphone
4. ✅ **IMPORTANT** : Cochez "Se souvenir de cet ordinateur"
5. Appuyez sur ENTRÉE dans le terminal pour commencer

**Les fois suivantes**, plus besoin de scanner le QR code ! 🎉

---

## 📊 Exemple d'utilisation

```bash
yacine@laptop:~/FREELANCE/sms_generator/sms_generator$ ./run.sh

🚀 Lancement du script d'envoi de SMS...
▶️  Démarrage du script...

======================================================================
🚀 SCRIPT D'ENVOI AUTOMATIQUE DE SMS VIA GOOGLE MESSAGES
======================================================================

📋 Nombre de numéros à traiter: 3
💬 Message à envoyer:
Bonjour, c'est Yacine.

🔧 Initialisation du navigateur Chrome...
✅ Navigateur initialisé avec succès!

⚠️  IMPORTANT: Assurez-vous que Google Messages est bien connecté!
   Appuyez sur ENTRÉE pour commencer l'envoi des SMS... [ENTRÉE]

📨 Envoi 1/3
📱 Traitement du numéro: 0612345678
✅ Message envoyé avec succès au 0612345678
⏸️  Pause de sécurité: 127 secondes (2 min 7 sec)...

📨 Envoi 2/3
📱 Traitement du numéro: 0698765432
✅ Message envoyé avec succès au 0698765432
⏸️  Pause de sécurité: 154 secondes (2 min 34 sec)...

📊 RÉSUMÉ DE L'ENVOI
✅ Succès: 3/3
❌ Échecs: 0/3
```

---

## 📁 Fichiers disponibles

| Fichier | Description |
|---------|-------------|
| `send_sms.py` | Script principal (même message pour tous) |
| `send_sms_personnalises.py` | Version avancée (messages différents) |
| `run.sh` | Lancement automatique du script principal |
| `run_personnalises.sh` | Lancement de la version personnalisée |
| `README.md` | Documentation complète |
| `GUIDE_RAPIDE.md` | Ce guide (résumé rapide) |

---

## 💡 Astuces

### Modifier les pauses entre SMS

Dans `send_sms.py`, changez les lignes ~69-70 :

```python
PAUSE_MIN = 60   # Minimum 1 minute
PAUSE_MAX = 180  # Maximum 3 minutes
```

### Version avec messages personnalisés

Si vous voulez envoyer des messages différents à chaque personne :

1. Ouvrez `send_sms_personnalises.py`
2. Modifiez le dictionnaire :

```python
CONTACTS_PERSONNALISES = {
    "0612345678": "Salut Jean, ça va?",
    "0698765432": "Bonjour Marie, merci!",
}
```

3. Lancez : `./run_personnalises.sh`

---

## 🆘 Problèmes courants

### Le QR code s'affiche à chaque fois
→ Vérifiez que le `CHROME_PROFILE_PATH` est correct  
→ Cochez "Se souvenir de cet ordinateur" lors de la connexion

### Erreur "chromedriver not found"
→ C'est géré automatiquement par `webdriver-manager`  
→ Assurez-vous d'avoir Chrome installé : `sudo apt install google-chrome-stable`

### Le script ne trouve pas les boutons
→ Google Messages peut changer son interface  
→ Le script essaie plusieurs sélecteurs automatiquement  
→ Si ça ne marche pas, contactez-moi

---

## 🔒 Rappels de sécurité

- ✅ Pause aléatoire de **1-3 minutes** entre chaque SMS
- ✅ Gestion d'erreurs : le script continue si un numéro échoue
- ✅ Logs détaillés de tous les envois
- ⚠️ N'envoyez des SMS qu'à des personnes consentantes
- ⚠️ Respectez les limites de votre opérateur

---

## 📞 Contact

**Yacine** - Décembre 2025

Pour toute question ou problème, consultez le `README.md` complet.

---

**Bon envoi de SMS ! 🚀📱**

