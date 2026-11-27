"""Build the editable 16:9 operator decks. Requires python-pptx 1.0.2."""
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent

OPEN = [
 ('01 / LE POINT DE DÉPART', 'Ce téléphone accepte-t-il une eSIM ?', 'Ouvre out/demo.html, puis appuie sur → pour avancer.', 'Orbit Mobile est fictif. La carte affiche Ready ; rien n’est activé.', 'On veut répondre au client sans exposer plus de données que nécessaire.'),
 ('02 / PRÉPARE LE LAB', 'Copie trois lignes. C’est tout.', 'git clone https://github.com/oussamanaffati/mwc-secure-coding-demo.git\ncd mwc-secure-coding-demo\nbash scripts/deploy.sh', 'Attends « OK » puis « Ready ». Ouvre le dossier out, puis demo.html.', 'Si tu veux juste projeter les scènes, dézippe le pack projection et ouvre out/demo.html.'),
 ('03 / VÉRIFIE LES OUTILS', 'On n’installe pas tout ce qu’on reçoit.', 'Copie : python3 demo.py intake\nPuis ouvre out/scanner-evidence.html.', 'HOLD = simulation. Les résultats Cisco sont de vrais rapports sur des témoins bénins.', 'Skill Scanner regarde la compétence. MCP Scanner regarde la définition de l’outil. Le détecteur AI BOM dresse un inventaire partiel.'),
 ('04 / ÉCRIS LA RÈGLE', 'Deux champs. Pas un de plus.', 'Copie : python3 demo.py coding\nPuis : python3 demo.py build', 'Le brouillon est refusé. Le contrat corrigé passe le build.', 'CodeGuard guide l’écriture et la revue. À l’écran, le contrôle est le petit test local de la démo.'),
 ('05 / RELIS LE CHANGEMENT', 'Le champ en trop disparaît.', 'Copie : python3 demo.py pr', 'Dans le diff, le signe − indique le champ retiré.', 'Cette revue est locale, pas une PR hébergée. Le but est que l’équipe sache exactement ce qu’elle accepte.'),
 ('06 / TESTE APRÈS LE BUILD', 'Vert au build. Rouge en staging.', 'Copie : python3 demo.py test', 'BASELINE FAIL, puis RELEASE PASS : la règle de revue du staging est respectée après correction.', 'Foundry fournit un plan pour le harnais. Antares et les modèles Frontier sont des options, non exécutées ici.'),
 ('07 / DÉPLACE LE CONTRÔLE', 'La prochaine erreur est bloquée plus tôt.', 'Copie : python3 demo.py feedback', 'NEXT BUILD BLOCK sur l’ancienne version ; NEXT BUILD PASS sur la version corrigée.', 'On transforme la preuve du test en règle de prévention, après revue humaine.'),
 ('08 / TERMINE', 'Corrige aussi à la source.', 'Copie : python3 demo.py supply', 'Akrites et Athena : coordination des correctifs open source, en dehors de ce lab.', 'Si le lab tombe, ouvre le deck local au même numéro et annonce : « Voici le replay. »'),
]

PAID = [
 ('00:00 / L’INCIDENT', 'Le roaming tombe. Les données restent.', '08:42. Le client est arrivé. Son téléphone capte, mais les données ne passent pas.', 'Lina, au support, doit écrire deux phrases utiles. Elle n’a pas besoin d’un identifiant abonné.', 'Ce que nous allons protéger, ce n’est pas un tableau de bord. C’est son deuxième clic.'),
 ('AVANT SCÈNE / PRÉPARATION', 'Vérifie quatre accès dans le lab.', 'Ouvre les consoles de test : Duo, Identity Intelligence, Secure Access et AI Defense. Suis CONFIGURATION.md.', 'Vérifie la licence, le groupe de démo, l’appli IA prise en charge et la route d’inspection.', 'Tout est géré dans le cloud. Le poste doit quand même envoyer le trafic vers le service et en reconnaître le certificat.'),
 ('00:40 / DUO', 'Est-ce bien Lina qui se connecte ?', 'Ouvre l’application de test protégée par Duo. Approuve ta propre demande.', 'Montre la confirmation sans filmer un code, un QR ou un identifiant secret.', 'Duo authentifie l’humain. Il n’analyse pas ce qu’il va coller dans le chat.'),
 ('01:30 / IDENTITY INTELLIGENCE', 'Quel compte vient de se connecter ?', 'Ouvre la fiche CII préparée ; montre les sources réellement reliées au compte fictif.', 'Ne montre que ce qui est présent. Pas de score de risque, ni de découverte d’agent inventés.', 'CII donne le contexte de l’identité. Dans cette démo, ce n’est pas lui qui bloque le prompt.'),
 ('02:15 / LE PREMIER CLIC', 'L’IA aide le support.', 'Ouvre l’application IA approuvée. Colle le prompt A depuis CONFIGURATION.md.', 'Une réponse courte apparaît, sans identifiant abonné ni délai inventé.', 'On ne coupe pas l’IA. On garde le bon usage.'),
 ('03:15 / LE DEUXIÈME CLIC', 'La même demande. Une donnée en trop.', 'Ouvre un nouveau chat, avec le même compte. Colle le prompt B synthétique depuis le guide.', 'Cherche le blocage ET la trace correspondante. Si la route n’est pas validée, n’envoie pas B.', 'L’application ne doit pas recevoir cette donnée via le flux testé. Ne revendique le blocage que si le lab l’a prouvé.'),
 ('04:35 / LA PREUVE', 'Voilà où le blocage a eu lieu.', 'Dans Secure Access, retrouve l’application, la règle et l’action. Dans AI Defense, montre l’usage découvert si validé.', 'Le journal DLP prouve la décision. La vue AI Defense montre l’application observée.', 'Duo et CII donnent le contexte de la connexion. Ils ne déclenchent pas ce blocage.'),
 ('05:35 / LE RETOUR AU SERVICE', 'On retire la donnée. Le travail reprend.', 'Recolle A. Obtiens une réponse. Si le live échoue, montre uniquement le clip validé, ou dis « illustration ».', 'Avant le MWC : A passe / B bloque / A repasse. Rien n’est configuré sur scène.', 'On a protégé l’abonné sans empêcher le support de faire son travail.'),
]


def color(s):
    return RGBColor.from_string(s)


def text(slide, value, x, y, w, h, size, ink='EDF5F9', bold=False, mono=False):
    tf = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0)
    for i, line in enumerate(value.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = 'Consolas' if mono else 'Aptos'
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color(ink)


def deck(name, label, rows, accent):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for i, (cue, title, action, evidence, line) in enumerate(rows, 1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = color('0A1821')
        text(slide, cue, .72, .40, 11.8, .45, 18, accent, True)
        text(slide, title, .72, 1.02, 11.95, 1.34, 36, bold=True)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.72), Inches(2.32), Inches(11.89), Inches(.025))
        bar.fill.solid(); bar.fill.fore_color.rgb = color('36515E'); bar.line.fill.background()
        text(slide, 'FAIS', .72, 2.55, 1.6, .38, 17, accent, True)
        text(slide, action, 2.15, 2.52, 10.35, 1.50, 19 if i == 2 and label == 'OPEN SOURCE' else 22, mono=i == 2 and label == 'OPEN SOURCE')
        text(slide, 'REGARDE', .72, 4.08, 1.5, .38, 17, accent, True)
        text(slide, evidence, 2.15, 4.04, 10.35, 1.15, 22)
        text(slide, 'DIS', .72, 5.46, 1.5, .38, 17, accent, True)
        text(slide, '« ' + line + ' »', 2.15, 5.42, 10.35, 1.18, 20, 'BED1DB')
        text(slide, f'ORBIT MOBILE / MWC / {label}                                      {i:02d} / {len(rows):02d}', .72, 6.92, 11.9, .35, 13, 'BED1DB')
        notes = slide.notes_slide.notes_text_frame
        if notes is not None:
            notes.text = f'{cue}\nFais : {action}\nRegarde : {evidence}\nDis : {line}'
    prs.save(ROOT / name)


if __name__ == '__main__':
    deck('01-Open-Source-Orbit-eSIM.pptx', 'OPEN SOURCE', OPEN, '6DE8DB')
    deck('02-SaaS-Orbit-Roaming.pptx', 'SAAS / LAB', PAID, 'FFD282')
