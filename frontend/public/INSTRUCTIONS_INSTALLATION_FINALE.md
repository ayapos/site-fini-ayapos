# 🚀 Instructions d'Installation - AyaPos Version Complète

## ✅ VOTRE REPOSITORY GITHUB

**Organisation :** Connected Organizations  
**Repository :** BONCORRECT

---

## 📥 ÉTAPE 1 : Cloner depuis VOTRE GitHub

```bash
git clone https://github.com/Connected-Organizations/BONCORRECT.git
cd BONCORRECT
```

**OU si l'URL exacte est différente, utilisez celle affichée sur votre page GitHub**

---

## 📥 ÉTAPE 2 : Télécharger le Backup

**IMPORTANT :** GitHub contient le code MAIS PAS les données MongoDB ni les images !

**Téléchargez le backup complet ici :**
```
https://content-manager-68.preview.emergentagent.com/ayapos_backup_complet_final.tar.gz
```

**Taille :** 38 MB  
**Contient :**
- MongoDB dump complet (18 collections, 68+ documents, 52 sections de contenu)
- 98 images (38 MB)

**Placez le fichier dans le dossier du projet :**
```bash
# Après avoir cloné le repo
cp ~/Downloads/ayapos_backup_complet_final.tar.gz ./
```

---

## 📦 ÉTAPE 3 : Installer les Prérequis

### 1. Node.js (Frontend)
- Téléchargez : https://nodejs.org/ 
- Version LTS 18.x ou 20.x

**Vérification :**
```bash
node --version  # Doit afficher v18.x ou v20.x
npm --version
```

### 2. Python (Backend)
- **Mac/Linux :** Python 3.8+ déjà installé généralement
- **Windows :** https://www.python.org/downloads/

**Vérification :**
```bash
python3 --version  # Doit afficher 3.8+
pip3 --version
```

### 3. MongoDB
**Windows :**
- Téléchargez : https://www.mongodb.com/try/download/community
- Installez avec les options par défaut
- Démarrez depuis "Services Windows"

**Mac :**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux :**
```bash
sudo apt-get update
sudo apt-get install -y mongodb
sudo systemctl start mongodb
```

**Vérification :**
```bash
mongosh --eval "db.version()"
```

---

## 🔓 ÉTAPE 4 : Extraire le Backup

```bash
# Dans le dossier BONCORRECT
tar -xzf ayapos_backup_complet_final.tar.gz
tar -xzf mongodb_backup.tar.gz
```

**Vérification :**
```bash
ls mongodb_backup/test_database/    # Plusieurs fichiers .bson
ls frontend/public/uploads/ | wc -l  # Doit afficher 98
```

---

## 💾 ÉTAPE 5 : Restaurer MongoDB

```bash
mongorestore --db=test_database mongodb_backup/test_database/ --drop
```

**Résultat attendu :**
```
finished restoring test_database.content (52 documents)
finished restoring test_database.blog (6 documents)
finished restoring test_database.products (10 documents)
...
68+ document(s) restored successfully
```

**Vérification :**
```bash
mongosh test_database --eval "db.content.countDocuments({})"
# Doit afficher : 52
```

---

## ⚙️ ÉTAPE 6 : Configuration des .env

### Backend : `backend/.env`

Créez le fichier `backend/.env` :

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

Créez le fichier `frontend/.env` :

```env
REACT_APP_BACKEND_URL=http://localhost:8001
WDS_SOCKET_PORT=0
REACT_APP_ENABLE_VISUAL_EDITS=false
ENABLE_HEALTH_CHECK=false
```

---

## 📦 ÉTAPE 7 : Installer les Dépendances

### Backend (Python)
```bash
cd backend
pip install -r requirements.txt
```

### Frontend (React)
```bash
cd ../frontend
npm install
```

---

## 🚀 ÉTAPE 8 : Lancer le Site

**Ouvrez 2 terminaux :**

### Terminal 1 - Backend
```bash
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

**Attendez ce message :**
```
INFO:     Uvicorn running on http://0.0.0.0:8001
```

### Terminal 2 - Frontend
```bash
cd frontend
npm start
```

**Attendez ce message :**
```
Compiled successfully!
Local: http://localhost:3000
```

---

## ✅ ÉTAPE 9 : Tester

Ouvrez votre navigateur : **http://localhost:3000**

### Checklist de Vérification :

#### Page Self-Order Kiosk (http://localhost:3000/self-order-kiosk)
- [ ] Banner "⚡ Augmentez vos ventes de 40%"
- [ ] 3 tablettes avec interfaces (388.00)
- [ ] Badge "-70% Temps d'attente" (vert)
- [ ] Badge "+40% Panier moyen" (bleu)
- [ ] **8 cartes de fonctionnalités** :
  - Interface tactile intuitive
  - Commande ultra-rapide
  - Support multilingue
  - Upselling intelligent
  - Disponible 24/7
  - Panier personnalisable
  - Paiement intégré
  - Design personnalisable
- [ ] **Section avantages** avec grandes images
- [ ] Formulaire de contact

#### Autres Pages
- [ ] Restaurant POS - Contenu complet
- [ ] Blog (6 articles)
- [ ] Admin Panel (http://localhost:3000/admin/login)
  - Email : emrah@ayapos.com
  - Password : Arden2018@

---

## 🎉 FÉLICITATIONS !

Votre site est maintenant **100% fonctionnel** avec :
- ✅ Contenu riche sur toutes les 69 pages
- ✅ MongoDB avec 68+ documents
- ✅ 98 images
- ✅ Admin Panel actif
- ✅ Backend complet

---

## 🔧 Dépannage Rapide

### MongoDB ne démarre pas :
```bash
# Mac
brew services restart mongodb-community

# Linux
sudo systemctl restart mongodb

# Windows : Services → MongoDB Server → Démarrer
```

### Port déjà utilisé :
```bash
# Port 8001 (backend)
lsof -ti:8001 | xargs kill -9

# Port 3000 (frontend)
lsof -ti:3000 | xargs kill -9
```

### Images manquantes :
```bash
# Vérifier
ls frontend/public/uploads/ | wc -l  # Doit être 98

# Si moins, ré-extraire
tar -xzf ayapos_backup_complet_final.tar.gz
```

---

## 📝 Résumé des Commandes

```bash
# 1. Cloner
git clone https://github.com/Connected-Organizations/BONCORRECT.git
cd BONCORRECT

# 2. Extraire backup
tar -xzf ayapos_backup_complet_final.tar.gz
tar -xzf mongodb_backup.tar.gz

# 3. Restaurer MongoDB
mongorestore --db=test_database mongodb_backup/test_database/ --drop

# 4. Installer
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# 5. Lancer (2 terminaux)
# Terminal 1: cd backend && uvicorn server:app --host 0.0.0.0 --port 8001 --reload
# Terminal 2: cd frontend && npm start
```

---

## 📞 Support

**Email :** emrah@ayapos.com

---

## ✅ Liens Importants

**Votre GitHub :**
```
https://github.com/Connected-Organizations/BONCORRECT
```

**Backup à télécharger :**
```
https://content-manager-68.preview.emergentagent.com/ayapos_backup_complet_final.tar.gz
```

---

🚀 **Bon développement !**
