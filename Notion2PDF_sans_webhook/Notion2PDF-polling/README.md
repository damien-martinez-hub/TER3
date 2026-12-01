# Notion2PDF — version sans automatisation payante

Le serveur interroge périodiquement une source de données Notion. Lorsqu'une page passe à `Demandé` dans `Export PDF`, il extrait ses propriétés et ses blocs, génère un PDF, puis écrit le lien dans `PDF` et passe le statut à `Terminé`. Aucun webhook ni automatisation Notion n'est utilisé.

## 1. Propriétés Notion

| Nom | Type | Configuration |
|---|---|---|
| `Export PDF` | Sélection | `En attente`, `Demandé`, `Terminé`, `Erreur` |
| `PDF` | URL | vide initialement |
| `Générer PDF` | Bouton | action « Modifier une propriété » : `Export PDF` → `Demandé` |

La formule `Page ID` avec `id()` est facultative : le serveur utilise l'identifiant de page renvoyé par l'API. Le bouton ne doit appeler aucune automatisation.

## 2. Intégration Notion

- Active les capacités de lecture du contenu et de mise à jour du contenu dans l'intégration.
- Partage la base avec l'intégration depuis les connexions de la base.
- Récupère le jeton secret et l'identifiant de la source de données (data source).
- Ne partage jamais le jeton et ne publie pas `.env`.

## 3. Installation

Python 3.10+ recommandé.

```bash
python -m venv .venv
```

Windows : `.venv\\Scripts\\activate`  
macOS/Linux : `source .venv/bin/activate`

```bash
pip install -r requirements.txt
```

Copie `.env.example` vers `.env`, puis renseigne `NOTION_TOKEN` et `NOTION_DATA_SOURCE_ID`. Vérifie que les noms des propriétés correspondent exactement à ceux de ta base.

## 4. Démarrage

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Ouvre `http://localhost:8000`. La réponse doit indiquer `status: running` et `configured: true`. Le serveur vérifie la base toutes les 30 secondes (`POLL_INTERVAL_SECONDS`). Il doit rester lancé pour détecter les demandes.

## 5. Test

1. Clique sur `Générer PDF` dans une ligne de la base.
2. Vérifie que `Export PDF` devient `Demandé`.
3. Attends un cycle de surveillance.
4. Le statut doit devenir `Terminé` et `PDF` doit contenir un lien.
5. Clique sur le lien pour ouvrir le fichier.

Pour refaire un export, clique à nouveau sur le bouton.

## 6. Accès au PDF depuis Internet

Avec `PUBLIC_BASE_URL=http://localhost:8000`, le lien est accessible uniquement depuis la machine qui exécute le serveur. Pour partager les PDF, héberge le serveur sur une machine accessible depuis Internet et configure `PUBLIC_BASE_URL` avec son URL HTTPS publique. Il n'y a pas besoin d'un webhook entrant : le serveur interroge lui-même l'API Notion.

## Limites de cette première version

Le texte, les titres, listes, citations, cases à cocher et blocs de code courants sont pris en charge. Les images ne sont pas incorporées dans le PDF (leur URL ou leur légende est affichée). Les tableaux Notion complexes et les mises en page avancées ne sont pas reproduits à l'identique.

## Dépannage

- **404 / object_not_found** : vérifie que la base est partagée avec l'intégration et que l'ID est celui de la source de données.
- **Erreur de mise à jour** : vérifie les noms exacts `Export PDF` et `PDF`, leurs types (Sélection et URL) et l'existence des options `Terminé` et `Erreur`.
- **Lien inaccessible depuis un autre appareil** : `localhost` désigne la machine locale ; déploie le serveur et change `PUBLIC_BASE_URL`.
