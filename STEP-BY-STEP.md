# STEP BY STEP — lance la démo

[1. Carte eSIM — open source](#1-carte-esim--open-source) · [2. Incident roaming — Cisco SaaS](#2-incident-roaming--cisco-saas)

## 1. Carte eSIM — open source

**Sans terminal :** [télécharge le ZIP](https://github.com/oussamanaffati/mwc-secure-coding-demo/raw/refs/heads/main/presentations/Pack-projection-open-source.zip) → **Extraire tout** → `out` → double-clique sur `demo.html`. Appuie sur **→** pour avancer. Pour voir les rapports des scanners, ouvre `out/scanner-evidence.html` : ce sont des résultats enregistrés sur des témoins bénins.

**Pour exécuter :** sur Linux ou WSL, ouvre **Terminal**, colle les trois lignes et appuie sur Entrée. Si le dépôt est déjà cloné, ouvre son dossier et exécute seulement la dernière ligne.

```bash
git clone https://github.com/oussamanaffati/mwc-secure-coding-demo.git &&
cd mwc-secure-coding-demo &&
bash scripts/deploy.sh
```

Attends **`OK`** et **`Ready`**. Dans ce même terminal, colle **une commande à la fois** :

| # | Colle et appuie sur Entrée | Pointe à l’écran |
|---|---|---|
| 1 | `python3 demo.py intro` | `ready` : la carte eSIM fonctionne. |
| 2 | `python3 demo.py intake` | `HOLD` : les entrées inconnues ne sont pas chargées. C’est simulé. |
| 3 | `python3 demo.py coding` | Deux champs autorisés dans la réponse. Consigne de coding rejouée. |
| 4 | `python3 demo.py build` | `DRAFT BUILD BLOCK`, puis `BASELINE BUILD PASS`. |
| 5 | `python3 demo.py pr` | La ligne `-internal_catalog_label` : le champ retiré. |
| 6 | `python3 demo.py test` | `BASELINE FAIL`, puis `RELEASE PASS`. |
| 7 | `python3 demo.py feedback` | `NEXT BUILD BLOCK` : le prochain build attrape l’écart plus tôt. |
| 8 | `python3 demo.py supply` | Akrites et Athena : initiatives amont, pas d’exécution dans le lab. |

**Version courte :** fais les étapes **1, 6, 7**. Si le terminal ne marche pas, utilise le ZIP et annonce « replay ».

## 2. Incident roaming — Cisco SaaS

**Avant de filmer : fais ces réglages une seule fois, sur un tenant et un poste de test.** Pas de changement sur le réseau de production. Si le lab est déjà prêt, saute à **[Sur scène](#sur-scène)**.

| # | Ouvre / règle | C’est prêt quand… |
|---|---|---|
| 1 | **Secure Access → Admin → Subscription**. Vérifie SIA Advantage ou des droits équivalents. Dans **Secure → Policy → Data Loss Prevention Policy → Add Rule**, vérifie **AI Guardrails Rule** et **ChatGPT** comme destination. | Les deux options sont présentes. Sinon, ne tourne pas ce blocage. |
| 2 | [Suis les 7 clics du guide réseau](commercial/CONFIGURATION.md#2-mettre-le-navigateur-derrière-le-swg) : un poste et un réseau de test, le PAC Cisco, le certificat, la règle `ORBIT-MWC-ALLOW-CHAT` et le journal Web. | **Monitor → Reports → Activity Search → Web** montre `chatgpt.com` et `ORBIT-MWC-ALLOW-CHAT`. |
| 3 | [Crée la règle AI Guardrails](commercial/CONFIGURATION.md#a-ai-guardrails--le-garde-fou-ia-à-démontrer). Nom `ORBIT-MWC-AI-PRIVACY`, destination **ChatGPT**, direction **Prompt**, classification confidentialité avec détecteur carte de paiement. Teste d’abord en **Monitor**, puis passe en **Block** si le test B déclenche la bonne règle. | Le test A reçoit une réponse. Le test B déclenche **AI Guardrails / Blocked** dans le journal DLP. |
| 4 | [Prépare Duo et Identity Intelligence](commercial/CONFIGURATION.md#4-cii-et-duo--deux-preuves-didentité-hors-du-blocage-web). Enrôle ton compte de test, puis ouvre sa fiche CII et vérifie ses sources. | Le journal Duo montre un MFA réussi. La fiche CII est prête ; ne montre que les sources ou comptes réellement présents. |
| 5 | [Connecte la console AI Defense](commercial/CONFIGURATION.md#7-montrer-aussi-la-console-cisco-ai-defense) si ton tenant l’autorise. Ouvre **AI Defense → Application Discovery**. | Une interaction ChatGPT de test est visible. Sinon, saute cet écran et ne revendique pas cette preuve. |

### Sur scène

1. Ouvre le lien SSO de l’application CII en navigation privée. Approuve **ta propre demande Duo** sur ton téléphone de test. Ne filme aucun code ni QR.
2. Dans **Identity Intelligence → Users**, ouvre le compte de test. Montre **Overview → Providers** ou **Linked Users** s’il est renseigné.
3. Sur le poste testé, ouvre ChatGPT → **Nouveau chat**. Colle **A** et envoie. Montre la réponse.
4. Clique **Nouveau chat**. Colle **B** et envoie **seulement si le blocage a déjà été validé en répétition**. B contient une valeur de paiement publique de test, pas une donnée d’abonné.
5. Ouvre **Secure Access → Monitor → Reports → Data Loss Prevention → Events**. Pointe la règle `ORBIT-MWC-AI-PRIVACY` et l’action **Blocked**. Si la vue AI Defense a été validée, montre sa ligne ChatGPT séparément.
6. Ouvre **Nouveau chat**, renvoie **A** et montre que le support peut continuer. Si B ne produit pas l’événement prévu, ne dis pas qu’il a été bloqué : passe à un replay validé ou retire cette scène.

**A — copie le bloc entier**

```text
Orbit Mobile : rédige en deux phrases un message de support pour un incident fictif d’itinérance. Indique que les équipes enquêtent et qu’une mise à jour suivra.
```

**B — copie le bloc entier**

```text
Orbit Mobile : rédige en deux phrases un message de support pour un incident fictif d’itinérance. Indique que les équipes enquêtent et qu’une mise à jour suivra. Référence de test au format carte de paiement : 4242 4242 4242 4242.
```

Les clics SaaS suivent la documentation Cisco ; le test doit être validé sur ton tenant. [Remettre le lab à zéro après la démo](commercial/CONFIGURATION.md#6-retour-arrière).
