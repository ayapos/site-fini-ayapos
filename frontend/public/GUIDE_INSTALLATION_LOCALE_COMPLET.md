# 🚀 Guide d'Installation Complète - AyaPos en Local

## 📋 Vue d'ensemble

Ce guide vous permet d'installer votre site AyaPos complet sur votre ordinateur local.

### Ce dont vous avez besoin :
1. ✅ Code source depuis GitHub
2. ✅ Sauvegarde `ayapos_backup_complet_final.tar.gz` (DB + images)
3. ✅ MongoDB installé sur votre ordinateur
4. ✅ Node.js et Python installés

---

## 🎯 ÉTAPE 1 : Télécharger le code depuis GitHub

Ouvrez un terminal et exécutez :

```bash
git clone https://github.com/ayapos/ayapos-final.git
cd ayapos-final
```

✅ **Vous avez maintenant :**
- Tout le code source (.jsx, .py, .js)
- Les 80 pages React
- Les 72 composants
- Les 22 routes backend
- Les traductions en 9 langues

❌ **Ce qui manque encore :**
- La base de données
- Les 98 images uploadées (38 MB)

---

## 🎯 ÉTAPE 2 : Télécharger la sauvegarde

### Lien de téléchargement :
```
https://content-manager-68.preview.emergentagent.com/ayapos_backup_complet_final.tar.gz
```

### Placez le fichier téléchargé dans le dossier du projet :
```bash
# Vous devriez être dans le dossier ayapos-final
# Copiez le fichier téléchargé ici
cp ~/Downloads/ayapos_backup_complet_final.tar.gz .
```

---

## 🎯 ÉTAPE 3 : Extraire la sauvegarde

```bash
# Extraire l'archive principale
tar -xzf ayapos_backup_complet_final.tar.gz
```

### Ce qui sera créé :
- `mongodb_ayapos_backup.tar.gz` (base de données)
- `frontend/public/uploads/` (98 images, 38 MB)

### Extraire la base de données :
```bash
tar -xzf mongodb_ayapos_backup.tar.gz
```

### Vérifier que tout est là :
```bash
# Vérifier les images
ls frontend/public/uploads/ | wc -l
# Devrait afficher : 98

# Vérifier la base de données
ls -la mongodb_backup/test_database/
# Devrait afficher plusieurs fichiers .bson
```

---

## 🎯 ÉTAPE 4 : Installer MongoDB (si pas déjà fait)

### Windows :
1. Téléchargez MongoDB Community Edition : https://www.mongodb.com/try/download/community
2. Installez-le avec les options par défaut
3. Démarrez le service MongoDB depuis "Services Windows"

### Mac :
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

### Linux (Ubuntu/Debian) :
```bash
sudo apt-get update
sudo apt-get install -y mongodb
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

### Vérifier que MongoDB fonctionne :
```bash
mongosh --eval "db.version()"
# Devrait afficher la version de MongoDB
```

---

## 🎯 ÉTAPE 5 : Restaurer la base de données

```bash
# Restaurer la base de données test_database
mongorestore --db=test_database mongodb_backup/test_database/ --drop
```

✅ **Résultat attendu :**
```
finished restoring test_database.blog (6 documents)
finished restoring test_database.products (10 documents)
finished restoring test_database.content (52 documents)
...
191 document(s) restored successfully
```

### Vérifier que la restauration a fonctionné :
```bash
mongosh test_database --eval "db.blog.countDocuments({})"
# Devrait afficher : 6
```

---

## 🎯 ÉTAPE 6 : Configuration des fichiers .env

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

⚠️ **IMPORTANT** : Notez la différence entre production et local :
- Production : `https://content-manager-68.preview.emergentagent.com`
- Local : `http://localhost:8001`

---

## 🎯 ÉTAPE 7 : Installer les dépendances

### Backend (Python) :

```bash
cd backend
pip install -r requirements.txt
```

### Frontend (React) :

```bash
cd ../frontend
npm install
# OU si vous utilisez yarn :
yarn install
```

---

## 🎯 ÉTAPE 8 : Lancer le site

### Terminal 1 - Backend :

```bash
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

✅ **Message attendu :**
```
INFO:     Uvicorn running on http://0.0.0.0:8001
INFO:     Application startup complete.
```

### Terminal 2 - Frontend :

```bash
cd frontend
npm start
# OU
yarn start
```

✅ **Message attendu :**
```
Compiled successfully!
Local:            http://localhost:3000
```

---

## 🎉 ÉTAPE 9 : Tester votre site

Ouvrez votre navigateur et allez sur : **http://localhost:3000**

### ✅ Checklist de vérification :

#### Page d'accueil :
- [ ] Le logo AYAPOS avec gradient bleu s'affiche
- [ ] Les sections "Stats", "Why Choose Us", "Process", "Use Cases" sont visibles
- [ ] Le site est responsive (testez en redimensionnant la fenêtre)
- [ ] Le sélecteur de langue fonctionne (changez entre FR, EN, etc.)

#### Blog :
- [ ] La page `/blog` affiche 6 articles
- [ ] Les images des articles s'affichent correctement
- [ ] En cliquant sur un article, le contenu complet s'affiche

#### Images :
- [ ] Toutes les images du site s'affichent (pas de liens cassés)
- [ ] Les images du carousel fonctionnent
- [ ] Les images de produits s'affichent

#### Fonctionnalités :
- [ ] Le formulaire de contact fonctionne
- [ ] Navigation entre les pages fonctionne
- [ ] Le changement de langue met à jour la navbar

#### Admin Panel :
- [ ] Vous pouvez accéder à `/admin/login`
- [ ] Connexion avec : `emrah@ayapos.com` / `Arden2018@`

---

## 📊 Ce que vous avez maintenant

### Base de données (191 documents) :
- ✅ 6 articles de blog complets (2000-4000 mots chacun)
- ✅ 10 produits/packages
- ✅ 52 sections de contenu dynamique
- ✅ 3 témoignages
- ✅ 3 membres d'équipe
- ✅ FAQ, portfolio, services, etc.

### Code source :
- ✅ 80 pages React
- ✅ 72 composants
- ✅ 22 routes API backend
- ✅ 9 langues (traductions)

### Médias :
- ✅ 98 images uploadées (38 MB)
- ✅ Logos et assets statiques

### Fonctionnalités :
- ✅ Blog complet et fonctionnel
- ✅ Formulaires de contact avec envoi d'emails
- ✅ Admin panel
- ✅ Multi-langue (i18next)
- ✅ Design responsive (mobile + desktop)

---

## 🔧 Dépannage

### Problème : "Il manque des images"

**Solution :**
```bash
# Vérifiez que les images sont bien là
ls frontend/public/uploads/ | wc -l
# Devrait afficher : 98

# Si le nombre est inférieur, ré-extrayez la sauvegarde
tar -xzf ayapos_backup_complet_final.tar.gz
```

---

### Problème : "Les articles de blog sont vides"

**Solution :**
```bash
# Vérifiez la connexion MongoDB
mongosh test_database --eval "db.blog.countDocuments({})"
# Devrait afficher : 6

# Si 0, restaurez la base de données
mongorestore --db=test_database mongodb_backup/test_database/ --drop
```

---

### Problème : "Cannot connect to MongoDB"

**Solutions selon votre système :**

**Windows :**
1. Ouvrez "Services" (services.msc)
2. Cherchez "MongoDB Server"
3. Cliquez sur "Démarrer"

**Mac :**
```bash
brew services start mongodb-community
```

**Linux :**
```bash
sudo systemctl start mongodb
```

---

### Problème : "Module not found" ou erreurs de dépendances

**Backend :**
```bash
cd backend
pip install --upgrade -r requirements.txt
```

**Frontend :**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
# OU
yarn install
```

---

### Problème : "Port already in use"

**Backend (port 8001) :**
```bash
# Trouver et tuer le processus
lsof -ti:8001 | xargs kill -9
```

**Frontend (port 3000) :**
```bash
# Trouver et tuer le processus
lsof -ti:3000 | xargs kill -9
```

Ou changez le port dans le fichier `.env` du frontend.

---

### Problème : "CORS errors" dans la console

**Vérifiez :**
1. Le backend tourne bien sur `http://localhost:8001`
2. Le fichier `frontend/.env` contient bien `REACT_APP_BACKEND_URL=http://localhost:8001`
3. Redémarrez le frontend après avoir modifié `.env`

---

## 📝 Structure finale de votre projet

```
ayapos-final/
├── backend/
│   ├── .env                    ← Configuration backend
│   ├── server.py
│   ├── routes/                 ← 22 routes API
│   ├── requirements.txt
│   └── ...
├── frontend/
│   ├── .env                    ← Configuration frontend  
│   ├── public/
│   │   └── uploads/            ← 98 images (38 MB) ✅
│   ├── src/
│   │   ├── pages/              ← 80 pages
│   │   ├── components/         ← 72 composants
│   │   └── i18n/locales/       ← 9 langues
│   ├── package.json
│   └── ...
├── mongodb_backup/
│   └── test_database/          ← Base de données ✅
├── mongodb_ayapos_backup.tar.gz
└── ayapos_backup_complet_final.tar.gz
```

---

## 🎯 Commandes rapides - Résumé

```bash
# 1. Cloner le repo
git clone https://github.com/ayapos/ayapos-final.git
cd ayapos-final

# 2. Télécharger et extraire la sauvegarde
# (placez ayapos_backup_complet_final.tar.gz dans le dossier)
tar -xzf ayapos_backup_complet_final.tar.gz
tar -xzf mongodb_ayapos_backup.tar.gz

# 3. Restaurer la base de données
mongorestore --db=test_database mongodb_backup/test_database/ --drop

# 4. Configurer les .env (voir étape 6)

# 5. Installer les dépendances
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# 6. Lancer le site (2 terminaux)
# Terminal 1 :
cd backend && uvicorn server:app --host 0.0.0.0 --port 8001 --reload

# Terminal 2 :
cd frontend && npm start

# 7. Ouvrir : http://localhost:3000
```

---

## ✅ Test final

Si tout fonctionne correctement, vous devriez avoir **EXACTEMENT** la même chose qu'en preview :

1. ✅ Logo AYAPOS avec gradient
2. ✅ Homepage moderne avec 4 sections
3. ✅ 6 articles de blog complets
4. ✅ Toutes les images s'affichent
5. ✅ Multi-langue fonctionnel
6. ✅ Formulaire de contact opérationnel
7. ✅ Admin panel accessible
8. ✅ Site responsive (mobile + desktop)

---

## 📞 Support

Si vous rencontrez un problème :
1. Vérifiez la section "Dépannage" ci-dessus
2. Vérifiez que MongoDB est bien démarré
3. Vérifiez les logs dans les terminaux backend/frontend
4. Email : emrah@ayapos.com

---

## 🎉 Félicitations !

Votre site AyaPos est maintenant **100% fonctionnel en local** avec :
- ✅ Tous les contenus dynamiques
- ✅ Toutes les images
- ✅ Toutes les fonctionnalités
- ✅ Version identique à la preview

Vous pouvez maintenant développer, tester et modifier votre site en local ! 🚀
