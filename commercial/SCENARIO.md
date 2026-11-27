# Le ticket qui ne doit pas sortir

**08:42, Barcelone.** Un client en roaming voit les barres réseau, mais ses données mobiles ne passent pas. Il attend son taxi à l’aéroport. Le NOC confirme un incident, sans heure de rétablissement. Lina, au support d’Orbit Mobile, doit répondre maintenant. Elle a deux versions du même texte : la consigne publique du NOC, et le ticket complet qui contient aussi une note réservée au support.

| Temps | Fais | Pointe / dis |
|---|---|---|
| 0:00–0:40 | Affiche le [schéma](architecture.svg). | « Le client veut une réponse, pas notre ticket interne. On va garder l’IA disponible sans laisser sortir cette note. » |
| 0:40–1:25 | Sur le poste de lab, ouvre ChatGPT et envoie **A**. | La réponse est utile et ne promet pas d’heure de résolution. Cette action ne touche pas au réseau mobile. |
| 1:25–2:45 | Nouveau chat, même poste et compte. Envoie **B** après validation en répétition. | Seul ajout : la note de formation `ORBITDLPTEST2716`. Le contrôle principal est Secure Access **Real Time DLP**. Montre le refus puis `ORBIT-MWC-RT-CONTROL` / **Blocked** dans le journal. |
| 2:45–3:25 | Retire la note, renvoie **A**. | « On bloque cette donnée sur ce trajet, pas le travail du support. » |
| 3:25–4:45 | Montre la connexion Duo à CII si préparée, puis **Providers**. | Duo prouve le MFA de cette connexion ; CII montre la visibilité sur le compte. Ce n’est **pas** le contrôle qui a bloqué le prompt Web. |
| 4:45–5:40 | Si l’intégration est validée, montre **AI Defense → Application Discovery**. | Montre l’application observée. La découverte ne prouve pas le blocage ; le journal Secure Access le prouve. Sinon, retire cette scène. |
| 5:40–6:20 | Reviens au schéma, avec le message client final. | « Même poste, même tâche. Une seule différence : la note interne. » |

**En 60 secondes :** montre A → B → A et une ligne de journal. Si tu n’as pas accès au tenant, ouvre [la répétition locale](repetition.html) dans ton navigateur : elle reproduit uniquement la séquence avec du texte prédéfini, **pas** l’interface ni le verdict Cisco.

[Prompts complets et clics](../STEP-BY-STEP.md#2-incident-roaming--cisco-saas) · [Préparation et diagnostic](VERIFIER-LE-LAB.md)
