# Revue critique — ce qu’on a retiré et pourquoi

| Version | Verdict |
|---|---|
| V1 : 4 consoles, 4 mini-démos | Rejetée. Les noms défilent mais personne ne voit ce qui change pour un opérateur. |
| V2 : agent autonome qui pilote la remédiation roaming | Rejetée. Dépendances aux systèmes OSS/BSS, aux droits et à des fonctions qui ne sont pas prouvées dans le tenant. Ce n’est ni simple ni SaaS seulement. |
| V3 : support en incident, un prompt utile puis un prompt bloqué | Retenue. Même travail et même infos publiques ; on modifie seulement le contenu protégé. La différence parle à un CISO et à un responsable du support. |

**Ce qui rendrait V3 mauvaise :** raconter un incident de cybersécurité plutôt qu’un incident roaming ; passer plus de temps sur la mise en place Duo que sur le moment A/B ; présenter une fiche CII comme la cause du blocage ; confondre découverte d’usage IA avec découverte d’un agent/NHI ; attribuer à « SaaS seulement » une inspection sans chemin de trafic ni certificat. Le film doit expliquer chacune de ces limites par les faits à l’écran, pas par un catalogue.

**Ce qui ferait évoluer la démo plus tard :** une variante agentic seulement après validation des droits, de l’inventaire agent/NHI et de l’autorisation par action dans le tenant. Pour le premier MWC, mieux vaut un vrai blocage simple qu’une chaîne de quatre intégrations supposées.

**Feu vert scène :** A fournit une réponse sans identifiant ni délai inventé ; B génère le blocage attendu et une trace attribuable ; CII et Duo montrent des preuves authentiques et distinctes ; aucun réglage tenant ni affichage de secrets sur scène. Si une preuve manque, retirer cette promesse ou montrer le clip validé. Ne pas présenter les slides comme des captures Cisco.

**Correction après revue de configuration :** le numéro de paiement synthétique ne garantit pas de correspondance AI Guardrails. On joue d’abord le marqueur exact avec Real Time DLP et on vérifie le journal **Web**, puis **DLP**, avant de filmer. Les anciens slides SaaS ne servent pas de conducteur ; suivre [le scénario à jour](SCENARIO.md).
