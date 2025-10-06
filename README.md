# Hello Jérémy - Module Odoo
Petit module créer pour apprendre à développer avec **Odoo 19**.
L'objectif est d'apprendre la structure d'un module Odoo, la logique du framework, et la création de modèles,
vues et menus simple.


## 🎯 Objectif
Découvrir comment fonctionne un module Odoo :
- créer un modèle (livre et auteurs)
- afficher les données dans Odoo (listes, formulaires, menus)
- comprendre la structure d'un module


## 📁 Contenu
- `models/` = contient les fichiers Python (`book.py`, `author.py`)
- `views/`  = contient les vues XML pour afficher les données
- `security/`  = gère les droits d'accés
- `__manifest__.py`  = décrit le module


## ⚙️ Installation & mise à jour

### 1. Lancer Odoo avec le module :
```bash
./odoo-bin -d rd-demo --addons-path="addons,../tutorials" -u hello_jb --stop-after-init
```

### 2. Accéder au module dans Odoo :
Menu: Hello Jérémy → Library


## 🧠 Ce que j'ai appris
Ce projet m’a permis de :

🧱 Comprendre la structure d’un module Odoo
 -Organisation des dossiers (models, views, security)
 -Fichiers de configuration (__manifest__.py, __init__.py)

🧩 Créer et relier des modèles Python
 -Définition de champs (Char, Date, Integer, Many2one, One2many)
 -Lien entre modèles avec des classes Python (models.Model)

🖥️ Définir des vues XML
 -Utilisation de <form> et <tree> pour afficher les données
 -Création de menus et d’actions associées

🧠 Déboguer et corriger les erreurs
 -Identifier les erreurs liées à un champ manquant ou un XML mal formé
 -Lire les messages d’erreur du terminal

🔁 Mettre à jour un module existant
 -Commande : -u hello_jb pour recharger les modifications


## ✅ Statut
- Module fonctionnel et visible sur Odoo
- Compréhension de base du développement sur le framework Odoo acquise


## 💻 Projet réalisé par **Jérémy Brunel**
🔗 [Portfolio](https://jeremy-brunel.fr)
