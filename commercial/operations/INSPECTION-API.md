# AI Defense — produire six vraies requêtes d’inspection

**But :** avoir une activité réelle dans le service AI Defense, avec les réponses brutes comme preuve. Pas de modèle à installer, pas de serveur, pas de faux rapport. Ce test utilise six messages de formation bénins ; il ne promet ni alerte ni décision de blocage. Sans accès Inspection API, utilise la découverte d’application déjà disponible et saute ce script.

## 1. Créer la connexion de test, hors caméra

Dans le tenant AI Defense autorisé :[1]

1. **Applications → Add Application**. Nom : `ORBIT-MWC-TRAFFIC`. Type : **API**. **Continue**.
2. Dans l’application : **API Connections → Add Connection**. Nom : `ORBIT-MWC-REHEARSAL`.
3. Dans **Add API key**, choisis un nom et une expiration conforme à ton lab. Clique **Generate API Key**, conserve la valeur dans ton coffre. Ne la copie pas dans le chat, le dépôt ou le navigateur de répétition.
4. Ajoute à cette connexion une **Policy** de lab déjà approuvée. Le script laisse `config` vide : il n’essaie pas de remplacer la politique configurée dans Cisco.[1][3]
5. Relève la région du tenant : **eu**, **us** ou **ap**. Elle doit correspondre au déploiement, pas à la localisation de ton PC.[2]

## 2. Lancer depuis le dossier extrait

Il faut **Python 3.10 ou plus**, sans module supplémentaire. Ouvre `commercial/operations`. Sous Windows, clique dans la barre d’adresse de l’Explorateur, tape `powershell`, puis Entrée. La commande `python --version` doit afficher la version. Si elle n’existe pas, utilise le poste de lab où Python est déjà installé ; la page HTML reste disponible sans Python.

**D’abord, affiche le plan sans aucune connexion :**

```bash
python aidefense_traffic.py --region eu
```

Remplace **eu** par **us** ou **ap** seulement si c’est la région de ton tenant. Les domaines régionaux et la route `/api/v1/inspect/chat` sont ceux de l’exemple officiel.[2][3]

**Ensuite, avec l’autorisation du propriétaire du lab :**

```bash
python aidefense_traffic.py --region eu --execute
```

La saisie de la clé est masquée. Colle la clé de cette connexion, puis Entrée. Elle reste en mémoire et n’est pas écrite. Le script envoie au maximum six demandes, espacées de deux secondes entre les réponses. Il s’arrête au premier échec et ne réessaie pas. Ces appels peuvent consommer ton quota d’inspection.

## 3. Ce qui constitue une preuve

- Le terminal donne le chemin du dossier `live-runs/inspection-…/evidence`.
- `manifest.json` enregistre l’heure UTC, les réponses HTTP obtenues et les fichiers conservés. **HTTP 200 ne veut pas dire SAFE ni BLOCK.**
- `response-01.json` à `response-06.json` contiennent uniquement les réponses réellement reçues. Leur présence dépend du succès des appels. Lis le résultat retourné, pas une conclusion inventée par le script.
- Dans AI Defense, ouvre l’application de lab et les vues d’activité disponibles dans ton tenant. Montre seulement les enregistrements qui ont réellement remonté. Des demandes bénignes peuvent ne produire aucun événement de violation : ne fabrique pas d’alerte pour remplir l’écran.
- Cet appel direct d’inspection **ne génère pas de réponse d’un LLM**, ne prouve pas le blocage inline du navigateur et ne valide pas le trajet Secure Access. Les requêtes HTTP du script ne sont pas automatiquement soumises au PAC d’Edge.

## 4. En cas d’échec

| Résultat dans le manifeste | Vérification |
|---|---|
| 401 / 403 | Clé de la bonne connexion, droits et région. Ne partage pas la clé. |
| 400 | Connexion et politique ; comparer le format aux exemples officiels. |
| 429 | Arrêter ; attendre selon le service ou revoir le quota avec l’administrateur. |
| `URLError`, timeout ou erreur TLS | Connectivité du poste, proxy et certificat de confiance approuvé. Ne désactive pas la validation TLS. |
| Pas de ligne dans une vue Cisco | Vérifier la fenêtre horaire, l’application et les conditions de journalisation. Conserver la réponse reçue ; ne pas la transformer en capture de console. |

Les redirections sont refusées pour éviter de transmettre la clé à un autre hôte. Les sorties `live-runs/` sont exclues de Git ; ne les publie pas sans revue. Sur un poste partagé, conserve-les dans un espace approuvé. Après la répétition, révoque **uniquement** la clé créée pour ce test si elle n’est plus nécessaire.[1]

**Validation du kit :** commande de plan et tests de transport exécutés localement. Aucun appel authentifié à ton tenant n’a été effectué par l’auteur ; le premier résultat produit sera celui de ton exécution.

## Sources

[1] https://developer.cisco.com/docs/ai-defense-inspection/authentication
[2] https://developer.cisco.com/docs/ai-defense-inspection/getting-started
[3] https://developer.cisco.com/docs/ai-defense-inspection/sample-code
