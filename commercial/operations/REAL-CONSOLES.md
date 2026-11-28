# Remplir les vraies consoles — une préparation, pas une mise en scène

Les **360 événements du fichier** sont un historique Orbit fictif, pas des logs Cisco. Les actions ci-dessous produisent de vraies demandes sur ton lab. Elles ne créent pas artificiellement des alertes ou des utilisateurs dans les produits.

## 1. Secure Access — l’activité Web

1. Sur le **poste déjà inspecté**, ouvre `https://policy.test.sse.cisco.com/`, puis ChatGPT. Vérifie la route, le certificat et la bonne identité dans [ce contrôle](../VERIFIER-LE-LAB.md).
2. Dans `OPEN-ME.html`, ouvre **2 · Trafic réel avant la prise**. Vérifie les trois destinations affichées. Si l’une n’est pas autorisée sur le lab, ne lance pas cette série et consulte seulement les pages approuvées à la main.
3. Coche la confirmation, clique **Ouvrir la visite 1 / 12**. Reviens sur la page, attends au moins cinq secondes, clique la visite suivante. Arrête après 12 au maximum. Ferme seulement les onglets de test.
4. Dans **Secure Access → Monitor → Reports → Activity Search → Web**, filtre la période de préparation et l’identité réelle du poste. Garde ce filtre ouvert pour la prise. Une page peut générer plusieurs requêtes ; **12 clics ne signifient pas 12 logs**.
5. Clique **Exporter les tentatives UTC** pour garder l’heure des demandes de navigation. Ce fichier ne dit pas que les requêtes ont abouti. Les événements Secure Access sont la preuve du trajet.
6. Fais deux répétitions de **synthèse → dossier interne → synthèse**, dans trois nouveaux chats. Retrouve le bon événement DLP. Filtre le rapport DLP sur la règle de lab et la période, pas sur tous les utilisateurs.

Les visites Cisco/GSMA sont du trafic Web normal. Le clic ChatGPT sans envoi de prompt ne prouve ni inspection de contenu ni découverte de tout l’usage IA.

## 2. Duo — les connexions de la relève

1. Utilise **un à trois comptes de test déjà autorisés** dans le lab. Ne crée pas les huit alias fictifs du décor pour avoir huit lignes à l’écran.
2. Chaque testeur ouvre, dans sa propre session fraîche, **une application déjà protégée par Duo**. Si le seul parcours préparé est le SSO de CII, garde ce parcours et annonce-le comme tel. Approuve uniquement la demande attendue.
3. Ouvre **Duo Admin Panel → Home → Full authentication log**. Filtre sur ces comptes, cette application et la période. Vérifie le succès et le facteur réellement utilisé.
4. Garde la vue d’historique ouverte. Sur scène, une seule connexion supplémentaire suffit. Pas de boucle de MFA, de demandes non sollicitées ou de création de faux échecs.

**À dire :** « Voici les connexions de notre relève de test. Duo prouve l’authentification ; ces lignes viennent d’actions réelles. »

## 3. Identity Intelligence — le contexte, pas un compteur de paquets

1. Vérifie les sources connectées dans **Identity Intelligence → Integrations**. Réutilise les connexions existantes, sans duplication ni droits supplémentaires pour meubler la vue.
2. Dans **Users → compte de test → Overview**, vérifie les **Providers** réellement présents. Montre **Linked Users** seulement si le lien appartient effectivement au même humain.
3. Prépare cette vue avant le jour J : une connexion récente n’assure pas une ingestion immédiate. Laisser le connecteur synchroniser ne signifie pas injecter un fichier de logs.
4. Le compte du prestataire dans le scénario reste fictif tant qu’un compte correspondant n’existe pas dans le tenant. Ne le transforme pas en score de risque CII inventé.

**À dire :** « Avant de partager le dossier, je peux retrouver le contexte du compte impliqué, au lieu de regarder un nom d’utilisateur isolé. »

## 4. AI Defense — deux voies, choisis celle disponible

**Voie la plus simple : découverte.** Si l’intégration Secure Access est déjà configurée, lance les prompts propres pendant la préparation puis vérifie **AI Defense → Application Discovery**. Affiche la ligne qui existe réellement ; pas de promesse de délai de remontée. [Connexion et prérequis](../CONFIGURATION.md#7-montrer-aussi-la-console-cisco-ai-defense).

**Voie d’activité API : six inspections.** Si ton abonnement inclut Inspection API, suis [INSPECTION-API](INSPECTION-API.md). Le script envoie six textes de formation au service Cisco et conserve ses réponses, sans modèle à installer. C’est une vraie requête d’inspection, pas un replay de log. Aucun résultat ni événement de sécurité n’est garanti avant exécution.

**À dire :** « L’activité de fond utilise des demandes bénignes. Une console calme côté alertes n’est pas une console vide de trafic. Voici la source de preuve utilisée : découverte d’application, ou réponses d’inspection du service. »

## Trois vérifications avant de filmer

- [ ] Les horaires des consoles correspondent au créneau de préparation ; le décor garde son **horloge fictive**, sans fausse corrélation à la seconde.
- [ ] Une preuve par produit est visible. Si tu n’as que deux preuves réelles, montre deux produits en live et présente les autres en architecture.
- [ ] Les noms, identités et réseaux de test sont masqués dans les exports publics. Aucun secret, code MFA ou client réel dans le film.

[Documentation produit utilisée](../SOURCES.md) · [Retour arrière du lab](../CONFIGURATION.md#6-retour-arrière)
