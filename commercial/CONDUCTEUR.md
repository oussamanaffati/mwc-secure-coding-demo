# Orbit Mobile — le roaming tombe, les données restent

**Le film : 6 min 20.** 08:42, à la sortie de l’avion, les clients voient des barres réseau, mais les données mobiles ne passent pas. Le NOC a publié un état de service. Lina, chez le partenaire de support, doit transformer cet état en réponse client en deux phrases. Le deuxième essai ajoute un numéro de paiement de test, comme si une note de facturation avait été copiée avec le ticket ; ce numéro teste un garde-fou de confidentialité, pas un détecteur d’identifiants télécom. Elle n’a besoin d’aucun identifiant d’abonné pour le faire. Le héros n’est ni un pirate ni un tableau de bord : c’est le deuxième clic, quand une note trop détaillée est bloquée alors que la réponse utile est déjà prête.

## Ce que tu montres

| Temps | Action opérateur | Ce que tu dis / ce qui doit être visible |
|---|---|---|
| 0:00–0:40 | Slide 1. Lire le ticket fictif, puis annoncer le délai du support. | « Le client ne veut pas connaître notre topologie. Il veut savoir s’il pourra réserver son taxi. » |
| 0:40–1:30 | Ouvrir la connexion de test protégée par Duo ; approuver **ta propre demande**. | Duo confirme la connexion de Lina. Ne pas filmer les identifiants, codes ou QR. |
| 1:30–2:15 | Ouvrir la fiche d’identité CII préparée sur le tenant de labo. | Montrer le compte et la source réellement corrélée ; ne pas inventer de score de risque, d’agent découvert ou de blocage. |
| 2:15–3:15 | Depuis le poste et la route contrôlés, envoyer le prompt A à l’application approuvée. | La réponse s’affiche : « Le support peut continuer. » Si une réponse varie, ne pas lui demander de garantir un délai. |
| 3:15–4:35 | Nouveau chat ; envoyer le prompt B synthétique. | Montrer le blocage avant la réponse **et** l’événement correspondant. Si l’événement manque, utiliser le clip vérifié : pas de blocage attribué au produit sans preuve. |
| 4:35–5:35 | Ouvrir le journal DLP filtré à la minute du test ; montrer l’application, la règle et l’action constatées. Si validée, montrer la ligne ChatGPT dans **AI Defense → Application Discovery**. | « Secure Access applique le garde-fou sur le trafic contrôlé. AI Defense apporte ici une vue de l’usage découvert. CII et Duo donnent le contexte de l’identité et de la connexion. » |
| 5:35–6:20 | Dupliquer la demande sans donnée protégée et obtenir une réponse. Conclure sur la slide. | « Le client reçoit une réponse. L’identifiant n’avait rien à faire dans la demande. » |

## Répétition imposée avant scène

- Faire A → B → A depuis la même machine et le même compte ; vérifier les résultats et le nom de règle sur deux passages. Un blocage DNS, de connexion ou d’accès à l’appli **n’est pas** une preuve de blocage de prompt.
- Préouvrir trois onglets au bon écran : connexion Duo, fiche CII, journal de Secure Access / AI Defense. Ne configurer aucune règle sur scène. Fixer la police à un niveau lisible ; enregistrer un clip de secours par preuve réellement obtenue en lab.
- Si le chemin navigateur n’est pas inspecté ou si le périmètre exact ne fonctionne pas : ne pas envoyer B sur une route non validée. Jouer le scénario avec le PowerPoint, dire « illustration » ou « replay de répétition », et retirer toute affirmation d’exécution live non prouvée.
- Pas de données abonnés, d’identifiants réels, d’accès au core, de création de SIM, de packet capture ou de manipulation d’identité non autorisée. Aucune licence ou configuration réelle n’a été appliquée par ce kit.

Lire ensuite [Configuration](CONFIGURATION.md), [Sources](SOURCES.md) et [Revue critique](REVUE.md).
