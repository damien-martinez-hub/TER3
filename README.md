# TER3

Connecteur OAuth pour Notion
 PROJET FAIT PAR DAMIEN
Une solution open source permettant de connecter une application web à Notion via OAuth 2.0, incluant le stockage sécurisé des jetons, la gestion des sessions via Redis, ainsi que des appels directs à l'API REST de Notion.



Ce dépôt est un « monorepo » TypeScript composé d'une interface front-end développée avec Next.js et d'un back-end Express. Il constitue une implémentation de référence pour les équipes souhaitant authentifier des utilisateurs via Notion, stocker des jetons en toute sécurité côté serveur, et interroger des pages ou des bases de données depuis une interface utilisateur dans le navigateur.



Pour commencer

1\. Cloner le répertoire

git clone <repo-url>

cd GenStudio-Notion

2\. Installations des dépendances

pnpm install

3\. Configuration des variables d'environment

Créer un fichier de variables d'environement dans GenStudio-Notion/.env.local



APP\_URL=http://localhost:3000



NOTION\_CLIENT\_ID=remplacer\_par\_le\_client\_id

NOTION\_CLIENT\_SECRET=remplacer\_par\_le\_client\_secret

NOTION\_REDIRECT\_URI=http://localhost:3000/api/auth/notion/callback

NOTION\_AUTH\_URL=https://api.notion.com/v1/oauth/authorize

NOTION\_API\_VERSION=2026-03-11



ENCRYPTION\_KEY=remplacer\_par\_une\_cle\_base64\_de\_32\_octets





DATABASE\_PATH=./.data/app-data.sqlite



NODE\_ENV=development

Généner une clé de chiffrement de jeton à l'aide de :



node -e "console.log(require('crypto').randomBytes(32).toString('base64'))"

Assurez-vous que l'URI de redirection de votre intégration Notion corresponde exactement à:



http://localhost:3000/api/auth/notion/callback

4\. Lancer l'application

pnpm dev

L'application s'exécute à l'adresse http://localhost:3000





1\. Ouvrir ta base de données

&#x20;   1. Ouvre Notion.

&#x20;   2. Accède à la base de données que tu souhaites connecter à Notion2PDF.



3\. Préparer ta base de données Notion

Ajoute ces quatre propriétés :

Nom	Type	Configuration

Page ID	Formule	id()

Export PDF	Sélection	Prêt, Demandé, Terminé, Erreur

PDF	URL	Vide initialement

Générer PDF	Bouton	Modifie Export PDF





2\. Comment Ajouter la propriété Page ID ?

Cette propriété permettra à Notion2PDF de connaître automatiquement l'identifiant de chaque page.

&#x20;   1. Clique sur le + situé à droite des colonnes.

&#x20;   2. Choisis Formule (Formula).

&#x20;   3. Nomme la propriété Page ID.

&#x20;   4. Ouvre l'éditeur de formule.

&#x20;   5. Saisis :

id()



Dans ton projet Notion2PDF, l'identifiant de la source de données (Data Source ID) correspond à l'identifiant de la structure qui contient les lignes de ta base de données Notion.

Comment trouver cet identifiant ?

Méthode 1 — Directement dans Notion

&#x20;   1. Ouvre ta base de données Notion.

&#x20;   2. Clique sur le menu « Paramètres » de la base.

&#x20;   3. Cherche Gérer les sources de données (Manage data sources).

&#x20;   4. Sélectionne Copier l'identifiant de la source de données (Copy data source ID).



1\. Accéder à la page des intégrations

Ouvre la page des paramètres.

Chercher la page « connexions » dans « fonctionnalités ».

Clique sur « Ajouter une nouvelle connexion » (Create a new integration).

Dans « outils pour les développeurs » , appuyer sur le bouton « nouvelle connexion» puis sélectionner « Méthode d’authentification » puis jetons d’API et enfin « créer une connexion ».

Valide avec le bouton de création.

Ensuite, copiez et enregistrez le token secret affiché. Copiez le token dans  NOTION\_TOKEN.

3\. Activer les permissions

Dans la configuration de ton intégration, ouvre l'onglet Capabilities (Capacités).

Active les permissions suivantes :

Permissions nécessaires pour Notion2PDF

Read content

Activé

Permet de lire les pages et les bases de données.

Update content

Inutile

Permet de modifier le contenu Notion.

Insert content

Inutile

Permet de créer du contenu dans Notion.

Pour notre générateur PDF, la permission de lecture suffit.



5\. Autoriser l'intégration sur ta base de données

C'est une étape indispensable !

&#x20;   1. Ouvre Notion.

&#x20;   2. Accède à la base de données que tu souhaites exporter.

&#x20;   3. Clique sur les trois petits points ... en haut à droite.

&#x20;   4. Ouvre Connexions (Connections).

&#x20;   5. Clique sur Connecter à (Connect to).

&#x20;   6. Recherche Notion2PDF.

&#x20;   7. Autorise la connexion.



Installation

&#x20;   1. Décompresse l'archive.

&#x20;   2. Ouvre un terminal dans le dossier du projet.

&#x20;   3. Installe les dépendances :

pip install -r requirements.txt

&#x20;   4. Copie .env.example vers .env.

&#x20;   5. Renseigne ton jeton Notion et l'identifiant de ta source de données.

&#x20;   6. Démarre le serveur :

uvicorn main:app --host 0.0.0.0 --port 8000







Maintenant, vous pouvez aller sur l’application Notion, allez dans « Notes » sélectionnez une ligne puis « modifier » puis cliquez sur « ajouter Export PDF » sélectionnez « demandé ».

Enfin, vous pouvez appuyer sur le bouton « Bouton » pour générer le pdf. Un lien local sera générer dans la propriété « URL » et vous dirigera vers votre PDF.



