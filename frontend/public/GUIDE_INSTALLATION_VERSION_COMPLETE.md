# 🚀 Guide d'Installation - AyaPos Version Complète

## ✅ Version avec TOUT le Contenu Riche

Ce guide vous permet d'installer votre site AyaPos complet avec :
- ✅ Contenu riche sur toutes les pages (8 fonctionnalités, 3 avantages, images multiples)
- ✅ MongoDB avec toutes les données
- ✅ Backend FastAPI fonctionnel
- ✅ Admin Panel actif
- ✅ 98 images (38 MB)
- ✅ 6 articles de blog complets

---

## 📥 ÉTAPE 1 : Télécharger le Code

### Option A : Depuis GitHub (Recommandé)

```bash
git clone https://github.com/ayapos/ayapos-final.git
cd ayapos-final
git checkout bf8b3fc
```

### Option B : Télécharger le ZIP
- Allez sur GitHub
- Téléchargez le ZIP
- Décompressez dans un dossier

---

## 📥 ÉTAPE 2 : Télécharger le Backup

**Lien de téléchargement :**
```
https://content-manager-68.preview.emergentagent.com/ayapos_backup_complet_final.tar.gz
```

**Placez le fichier dans le dossier du projet :**
```bash
# Copiez le fichier téléchargé
cp ~/Downloads/ayapos_backup_complet_final.tar.gz ./
```

---

## 📦 ÉTAPE 3 : Installer les Prérequis

### Node.js (Frontend)
Téléchargez depuis : https://nodejs.org/ (Version LTS 18.x ou 20.x)

**Vérification :**
```bash
node --version  # Doit afficher v18.x ou v20.x
npm --version
```

### Python (Backend)
**Mac/Linux :**
```bash
python3 --version  # Doit afficher 3.8+
pip3 --version
```

**Windows :**
Téléchargez depuis : https://www.python.org/downloads/

### MongoDB
**Windows :**
- Téléchargez : https://www.mongodb.com/try/download/community
- Installez avec les options par défaut
- Démarrez le service MongoDB depuis "Services Windows"

**Mac :**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux (Ubuntu/Debian) :**
```bash
sudo apt-get update
sudo apt-get install -y mongodb
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

**Vérification :**
```bash
mongosh --eval "db.version()"
```

---

## 🔓 ÉTAPE 4 : Extraire le Backup

```bash
# Dans le dossier du projet
tar -xzf ayapos_backup_complet_final.tar.gz
tar -xzf mongodb_backup.tar.gz
```

**Vérification :**
```bash
ls mongodb_backup/test_database/    # Doit afficher plusieurs fichiers .bson
ls frontend/public/uploads/ | wc -l  # Doit afficher : 98
```

---

## 💾 ÉTAPE 5 : Restaurer MongoDB

```bash
mongorestore --db=test_database mongodb_backup/test_database/ --drop
```

**Résultat attendu :**
```
finished restoring test_database.blog (6 documents)
finished restoring test_database.products (10 documents)
finished restoring test_database.content (52 documents)
...
191 document(s) restored successfully
```

**Vérification :**
```bash
mongosh test_database --eval "db.content.countDocuments({})"
# Doit afficher : 52
```

---

## ⚙️ ÉTAPE 6 : Configuration

### Backend : `backend/.env`

Créez ou modifiez le fichier `backend/.env` :

```env
MONGO_URL="mongodb://localhost:27017"
DB_NAME="test_database"
CORS_ORIGINS="*"

# Email Configuration
EMAIL_HOST="smtp.gmail.com"
EMAIL_PORT="587"
EMAIL_USER="ayazemrah87@gmail.com"
EMAIL_PASSWORD="nhcrzmdvepfpxqtj"
EMAIL_FROM="ayazemrah87@gmail.com"
EMAIL_TO="emrah@ayapos.com"
```

### Frontend : `frontend/.env`

Créez ou modifiez le fichier `frontend/.env` :

```env
REACT_APP_BACKEND_URL=http://localhost:8001
WDS_SOCKET_PORT=0
REACT_APP_ENABLE_VISUAL_EDITS=false
ENABLE_HEALTH_CHECK=false
```

---

## 📦 ÉTAPE 7 : Installer les Dépendances

### Backend
```bash
cd backend
pip install -r requirements.txt
```

⏱️ **Temps : 2-3 minutes**

### Frontend
```bash
cd ../frontend
npm install
# OU si vous utilisez yarn :
yarn install
```

⏱️ **Temps : 3-5 minutes**

---

## 🚀 ÉTAPE 8 : Lancer le Site

### Terminal 1 - Backend
```bash
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

**Message attendu :**
```
INFO:     Uvicorn running on http://0.0.0.0:8001
INFO:     Application startup complete.
```

### Terminal 2 - Frontend
```bash
cd frontend
npm start
# OU
yarn start
```

**Message attendu :**
```
Compiled successfully!
Local:            http://localhost:3000
```

---

## ✅ ÉTAPE 9 : Tester le Site

Ouvrez votre navigateur : **http://localhost:3000**

### Checklist de Vérification :

#### ✅ Homepage
- [ ] Logo AYAPOS s'affiche
- [ ] Navbar fonctionne
- [ ] Popup promotionnel apparaît
- [ ] Changement de langue fonctionne

#### ✅ Page Self-Order Kiosk (http://localhost:3000/self-order-kiosk)
- [ ] Banner "⚡ Augmentez vos ventes de 40%"
- [ ] 3 tablettes avec interfaces visibles
- [ ] Badge "-70% Temps d'attente"
- [ ] Badge "+40% Panier moyen"
- [ ] 8 cartes de fonctionnalités
- [ ] Section avantages avec grandes images
- [ ] Formulaire de contact

#### ✅ Page Restaurant POS
- [ ] Hero section complète
- [ ] Stats : 700+ Restaurants, 99% Satisfaction
- [ ] 3 packages de pricing
- [ ] Fonctionnalités détaillées

#### ✅ Blog (http://localhost:3000/blog)
- [ ] 6 articles s'affichent
- [ ] Images des articles chargent
- [ ] Clic sur un article fonctionne

#### ✅ Admin Panel (http://localhost:3000/admin/login)
- [ ] Email : emrah@ayapos.com
- [ ] Password : Arden2018@
- [ ] Dashboard s'affiche

---

## 🎉 FÉLICITATIONS !

Votre site AyaPos est maintenant **100% fonctionnel** en local avec :
- ✅ TOUT le contenu riche
- ✅ 69 pages complètes
- ✅ MongoDB avec 191 documents
- ✅ 98 images (38 MB)
- ✅ Admin Panel actif
- ✅ 6 articles de blog complets
- ✅ 9 langues

---

## 🔧 Dépannage

### Problème : MongoDB ne démarre pas

**Windows :**
1. Ouvrez "Services" (services.msc)
2. Cherchez "MongoDB Server"
3. Cliquez sur "Démarrer"

**Mac :**
```bash
brew services restart mongodb-community
```

**Linux :**
```bash
sudo systemctl restart mongodb
```

### Problème : Port 8001 déjà utilisé

```bash
# Trouver et tuer le processus
lsof -ti:8001 | xargs kill -9
```

### Problème : Port 3000 déjà utilisé

```bash
# Trouver et tuer le processus
lsof -ti:3000 | xargs kill -9
```

### Problème : Images ne s'affichent pas

```bash
# Vérifier que les images sont bien là
ls frontend/public/uploads/ | wc -l
# Doit afficher : 98

# Si moins, ré-extraire le backup
tar -xzf ayapos_backup_complet_final.tar.gz
```

### Problème : Contenu des pages vide

```bash
# Vérifier MongoDB
mongosh test_database --eval "db.content.countDocuments({})"
# Doit afficher : 52

# Si 0, restaurer la base
mongorestore --db=test_database mongodb_backup/test_database/ --drop
```

---

## 📝 Résumé des Commandes Rapides

```bash
# 1. Cloner
git clone https://github.com/ayapos/ayapos-final.git
cd ayapos-final
git checkout bf8b3fc

# 2. Extraire backup
tar -xzf ayapos_backup_complet_final.tar.gz
tar -xzf mongodb_backup.tar.gz

# 3. Restaurer MongoDB
mongorestore --db=test_database mongodb_backup/test_database/ --drop

# 4. Installer dépendances
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# 5. Lancer (2 terminaux)
# Terminal 1:
cd backend && uvicorn server:app --host 0.0.0.0 --port 8001 --reload

# Terminal 2:
cd frontend && npm start
```

---

## 📞 Support

- **Email :** emrah@ayapos.com
- **Documentation MongoDB :** https://www.mongodb.com/docs/
- **Documentation React :** https://react.dev/

---

## ✅ Version Confirmée

**Commit Git :** bf8b3fc  
**Date :** Décembre 2025  
**Status :** ✅ Testé et fonctionnel  
**Contenu :** 100% Complet

🚀 **Bon développement !**
