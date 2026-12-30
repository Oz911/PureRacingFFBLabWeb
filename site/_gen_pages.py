# Génère les pages des modules du site Pure Racing FX (même modèle que training.html).
import html, sys
OUT = sys.argv[1]
# À augmenter quand site.css ou site.js changent : les navigateurs gardent l'ancien fichier 10 min.
VERSION = '42'
# Captures refaites : nouveau paramètre pour que les navigateurs ne gardent pas l'ancienne image.
CAPV = {'inge-strategie.jpg': '20261216', 'selecteur.jpg': '20261227b', 'selecteur-page.jpg': '20261227', 'spotter.jpg': '20261230'}

HEAD = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} · Pit Box · Pure Racing FX</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:ital,wght@0,600;0,700;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v={V}">
<link rel="stylesheet" href="theme-clair.css?v=3">
</head>
<body class="clair">
'''
MIC = '<svg width="26" height="26" viewBox="0 0 24 24"><path d="M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3z"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>'
TONES = ['tone-steel', 'tone-navy', 'tone-black', 'tone-navy']

def hero(p):
    chips = ''.join(f'<span class="{"red" if i == 0 and p.get("chip_red", True) else ""}">{c}</span>' for i, c in enumerate(p['chips']))
    return f'''<!-- ================= EN-TÊTE DU MODULE ================= -->
<header class="mhero">
  <div class="bg" style="background-image:url(img/{p['img']})"></div>
  <div class="veil"></div>
  <div class="wrap">
    <div class="crumbs"><a data-page="accueil">Pit Box</a> › <b>Module {p['num']}</b> · {p['name']}</div>
    <h1>{p.get('h1') or 'Pure Racing <span>' + p['title'] + '</span>'}</h1>
    <div class="sub">{p['sub']}</div>
    <p class="lead">{p['lead']}</p>
    <div class="chips">{chips}</div>{'<div class="band-dev">En cours de développement</div>' if p.get('dev') else ''}
  </div>
</header>
'''

def feature(f, i):
    tone = f.get('tone', TONES[i % len(TONES)])
    rev = ' rev' if i % 2 else ''
    body = ''.join(f'<p>{x}</p>' for x in f.get('paras', []))
    if f.get('bullets'):
        body += '<ul>' + ''.join(f'<li><span>{b}</span></li>' for b in f['bullets']) + '</ul>'
    if f.get('radio'):
        right = '<div class="radio">' + ''.join(f'<div class="bubble">{MIC}<p>« {q} »<small>{s}</small></p></div>' for q, s in f['radio']) + '</div>'
    else:
        note = f'<p class="capnote">{f["note"]}</p>' if f.get('note') else ''
        right = f'<div><div class="cap"><img src="captures/{f["cap"]}?v={CAPV.get(f["cap"], "20261215f")}" alt="{html.escape(f["alt"])}" loading="lazy"></div>{note}</div>'
    idattr = f' id="{f["id"]}"' if f.get('id') else ''
    return f'''<section class="{tone}"{idattr}>
  <div class="wrap feat{rev}">
    <div class="txt">
      <div class="kicker">{f['kicker']}</div>
      <h2>{f['h2']}</h2>
      {body}
    </div>
    {right}
  </div>
</section>
'''

def boxes(b, tone):
    rows = ''
    for grp in b['groups']:
        rows += '<div class="grid3">' + ''.join(
            f'<div class="box">{"<span class=k>" + k + "</span>" if k else ""}<b>{t}</b><p>{d}</p></div>' for k, t, d in grp) + '</div>'
    return f'''<section class="{tone}">
  <div class="wrap">
    <div class="kicker">{b['kicker']}</div>
    <h2>{b['h2']}</h2>
    {'<p class="lead">' + b['lead'] + '</p>' if b.get('lead') else ''}
    {rows}
  </div>
</section>
'''

def table(rows, tone):
    tr = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return f'''<!-- ================= BON À SAVOIR ================= -->
<section class="{tone}">
  <div class="wrap">
    <div class="kicker">Bon à savoir</div>
    <h2>Avant <span>de commencer</span></h2>
    <div class="tbl">
      <table class="ref">
        <thead><tr><th>Point</th><th>Ce qu'il faut savoir</th></tr></thead>
        <tbody>{tr}</tbody>
      </table>
    </div>
  </div>
</section>
'''

def showcase(c):
    shots = ''.join(f'''<figure class="pbx-shot">
          <img src="img/dash/pitbox/{x['img']}" alt="PRD PIT BOX, écran {html.escape(x['name'])}" width="800" height="447" loading="lazy">
          <figcaption><b>{x['name']}</b>{'<span class="pbx-tag">' + x['tag'] + '</span>' if x.get('tag') else ''}<p>{x['desc']}</p></figcaption>
        </figure>''' for x in c['screens'])
    return f'''<!-- ================= VITRINE PRD PIT BOX ================= -->
<section class="pbx-show" id="prd-pit-box">
  <div class="wrap">
    <div class="kicker">{c['kicker']}</div>
    <h2>{c['h2']}</h2>
    <div class="pbx-top">
      <figure class="pbx-main"><img src="img/dash/pitbox/{c['main']['img']}" alt="PRD PIT BOX, écran {html.escape(c['main']['name'])}" width="1400" height="782">
        <figcaption><b>{c['main']['name']}</b><span class="pbx-tag">{c['main']['tag']}</span><p>{c['main']['desc']}</p></figcaption></figure>
      <div class="pbx-txt">
        {''.join('<p>' + t + '</p>' for t in c['paras'])}
        <div class="pbx-get"><span class="dfull">Pit Box Full version</span>
          <p>{c['get']}</p>
          <a class="btn red" href="{c['url']}" target="_top" rel="noopener">{c['btn']}</a></div>
      </div>
    </div>
    <div class="pbx-grid">{shots}</div>
  </div>
</section>
'''

def nxt(n):
    return f'''<!-- ================= SUITE ================= -->
<section class="tone-navy">
  <div class="wrap">
    <div class="next">
      <div>
        <div class="t">{n['t']}</div>
        <p>{n['p']}</p>
      </div>
      <div class="links">
        <a class="btn" data-page="{n['page']}">{n['label']} →</a>
        <a class="btn red" data-prfx="download" target="_top" href="#">Télécharger Pit Box</a>
        <a class="btn" data-prfx="discord" target="_blank" rel="noopener" href="#">Rejoindre le Discord</a>
      </div>
    </div>
  </div>
</section>
'''

def page(p):
    s = HEAD.replace('{V}', VERSION).format(name=p['name'], desc=html.escape(p['desc'])) + hero(p)
    if p.get('showcase'):
        s += showcase(p['showcase'])
    for i, f in enumerate(p['features']):
        s += feature(f, i)
    n = len(p['features'])
    if p.get('boxes'):
        s += boxes(p['boxes'], TONES[n % len(TONES)]); n += 1
    s += table(p['table'], 'tone-steel' if TONES[(n - 1) % len(TONES)] != 'tone-steel' else 'tone-black')
    s += nxt(p['next']) + '\n<script src="site.js?v=' + VERSION + '"></script>\n</body>\n</html>\n'
    open(f"{OUT}/{p['file']}", 'w', encoding='utf-8').write(s)

PAGES = [
# ------------------------------------------------------------------ SPOTTER
dict(file='spotter.html', num='01', name='Spotter', title='Spotter', img='spotter.jpg',
  desc="Spotter, module de Pit Box : tes yeux autour de la voiture, à la radio et en français. Voitures autour, drapeaux, stands, météo, questions à la voix.",
  sub="Tes yeux <span>autour de la voiture</span>",
  lead="Pas de HUD, pas d'overlay : ton spotter te parle dans le casque, en français. Voitures à gauche et à droite, drapeaux, stands, météo. Tes yeux restent sur la piste.",
  chips=['Le Mans Ultimate', 'En français', 'À la voix', 'Un bouton du volant'],
  features=[
    dict(kicker='En piste', h2='Il voit <span>ce que tu ne vois pas</span>', cap='spotter.jpg', alt='Page Spotter : les quatre voix de la radio, leur volume et leurs annonces',
      bullets=["<b>Voiture à gauche, à droite</b>, trois de front, puis « dégagé ».",
               "<b>Drapeaux</b>, <b>tour invalidé</b>, <b>pénalités</b>.",
               "<b>Stands</b> : l'entrée qui approche et de quel côté, le limiteur, le retour en piste.",
               "<b>Pneus</b>, <b>carburant</b> et <b>météo</b> : la pluie qui arrive, la piste qui sèche."],
      note="Tu choisis ce qu'il annonce : volume, voix, sujets."),
    dict(kicker='À la voix', h2='Pose <span>tes questions</span>', tone='tone-navy',
      paras=["Un bouton du volant, et tu parles. La réponse arrive tout de suite, sans quitter la piste des yeux."],
      radio=[("Carburant : 42 litres, environ 6 tours et demi.", "Toi : « carburant »"), ("Devant, à 1 seconde 2.", "Toi : « écart devant »"), ("Entrée des stands dans cent mètres.", "Annonce : stands")]),
    dict(kicker='Le lien avec l\'écurie', h2='Toute l\'écurie <span>à la radio</span>', cap='accueil.jpg', alt="Accueil de Pit Box : les modules et la bascule jeu / Pit Box",
      paras=["Le Spotter porte la voix de toute l'écurie : tes ingénieurs te parlent par sa radio."],
      bullets=["<b>« Active Motion »</b>, <b>« coupe Engine »</b> : les modules à la voix.",
               "<b>Repères</b> : dis « survirage » en roulant, l'ingénieur de course le retrouve sur la carte.",
               "<b>Bascule jeu ↔ Pit Box</b> sur un bouton du volant."]),
  ],
  table=[("Jeu", "Le Mans Ultimate uniquement."),
         ("Micro", "N'importe quel micro ou casque reconnu par Windows."),
         ("Voix", "Près de 900 phrases enregistrées en français."),
         ("Offre", "Pit Box Starter (gratuit) : le Spotter et les trois ingénieurs à Spa-Francorchamps. Pit Box Full (offert aux donateurs dès un café) : les 20 circuits de LMU, et chaque nouvelle version en avant-première.")],
  next=dict(t='Ensuite : <span>l\'ingénieur performance</span>', p="Où tu perds du temps, virage par virage.", page='training', label='02 · Ingénieur performance')),

# ------------------------------------------------------------------ INGÉNIEUR DE COURSE
dict(file='ingenieur.html', num='03', name='Ingénieur de course', title='Ingénieur de course', img='ingenieur.jpg',
  h1='Ingénieur <span>de course</span>',
  desc="Ingénieur de course, module de Pit Box pour Le Mans Ultimate : ta dernière séance vue par l'ingénieur, ton setup en couleur et les réglages à essayer.",
  sub='Que régler <span>sur la voiture</span>',
  lead="Entre deux relais, au garage. Ton ingénieur fait le bilan complet de la voiture : ce qu'elle a fait en piste, ce que tu lui as dit à la radio, pneus, freins, grilles, suspensions. Il te propose ses réglages d'un coup, au cran près, et sur un « oui » il les change directement dans la voiture.",
  chips=['Le Mans Ultimate', 'Ton ressenti + la télémétrie', 'Réglages appliqués sur un « oui »', 'Sur ta tablette'],
  features=[
    dict(kicker='Ta dernière séance', h2='Ton setup, <span>en couleur</span>', cap='inge-accueil.jpg', alt="Accueil de l'ingénieur de course : la voiture vue de dessus, chaque réglage en couleur et les réglages proposés",
      paras=["Ta voiture vue de dessus, chaque réglage à sa place avec sa position (« 7 sur 9 ») : vert c'est bon, orange à surveiller, rouge à changer."],
      bullets=["<b>Les conditions</b> de la séance : météo, état de la piste, ta voiture et sa marque, l'essence.",
               "<b>Les pneus</b> roue par roue : température, pression, carrossage.",
               "<b>Ce qu'il propose</b> : tous les réglages utiles du relais, en bloc, dans le bon ordre. Chaque proposition dit d'où elle vient : ton ressenti ou ce qu'il a vu, et à quel point il en est sûr (confirmé, probable, à vérifier).",
               "<b>Revenir en arrière</b> : « annule les réglages » à la radio, ou un bouton sur la page, et tout redevient comme avant."]),
    dict(kicker='Ton ressenti', h2='Ta radio, <span>vérifiée par la télémétrie</span>', cap='inge-setup.jpg', alt='Setup détaillé et points détectés : ressenti à la radio croisé avec la télémétrie',
      paras=["Dis « sous-virage », « survirage », « blocage » ou « motricité » à la radio en roulant, et si tu veux le moment : « sous-virage en entrée », « au milieu », « en sortie ». Le repère est posé à cet endroit du circuit, et l'ingénieur te répond tout de suite quand la voiture le confirme."],
      bullets=["<b>Croisé, pas l'un ou l'autre</b> : il regarde la télémétrie au même endroit. Un ressenti que tu répètes compte, même s'il ne le retrouve pas, et il te dit ce qu'il en pense.",
               "<b>Ce que tu n'as pas dit</b> : un arrière qui décroche, un avant qui ne pivote pas, un tête-à-queue, repérés tout seuls. Après un vibreur, c'est un conseil de pilotage, pas un réglage.",
               "<b>Ton setup complet</b> à côté, les réglages concernés en couleur."]),
    dict(kicker='Pneus, freins, suspensions', h2='Le détail, <span>roue par roue</span>', cap='inge-pneus.jpg', alt='Pneumatiques : températures et pressions roue par roue, évolution sur la séance',
      bullets=["<b>Pneus</b> : intérieur, centre, extérieur et pressions, comme sur le HUD du jeu, tour par tour.",
               "<b>Freins</b> : écopes trop ouvertes ou trop fermées, blocages.",
               "<b>Moteur</b> : eau, huile, grilles de radiateur.",
               "<b>Suspensions et assiette</b> : hauteurs, talonnage, débattement."]),
  ],
  boxes=dict(kicker='Au garage', h2='Un pas <span>à la fois</span>',
    groups=[[('01', 'Tu ressens', "Sous-virage, survirage, blocage : dis-le à la radio en roulant, le repère se pose sur la carte."),
             ('02', 'Il propose', "Au retour au garage, à la radio : le bilan complet du relais et ses réglages, au cran près."),
             ('03', 'Tu essaies', "Sur un « oui », les réglages sont changés dans la voiture : tu repars tout de suite. Ça ne te va pas ? « Annule les réglages », et tout redevient comme avant.")]]),
  table=[("Jeu", "Le Mans Ultimate uniquement : le setup est relevé dans le garage du jeu pendant que tu roules."),
         ("Séances", "Les mêmes séances que l'ingénieur performance : rien à recharger."),
         ("Conseils", "Des pistes à essayer en piste : ton ressenti a le dernier mot."),
         ("Offre", "Pit Box Starter (gratuit) : à Spa-Francorchamps. Pit Box Full (offert aux donateurs dès un café) : les 20 circuits de LMU, et chaque nouvelle version en avant-première.")],
  next=dict(t='Ensuite : <span>l\'ingénieur stratégie</span>', p="Quand s'arrêter, et avec quoi.", page='strategie', label='04 · Ingénieur stratégie')),

# ------------------------------------------------------------------ INGÉNIEUR STRATÉGIE
dict(file='strategie.html', num='04', name='Ingénieur stratégie', title='Ingénieur stratégie', img='engineer.jpg',
  h1='Ingénieur <span>stratégie</span>',
  desc="Ingénieur stratégie, module de Pit Box pour Le Mans Ultimate : le plan de course en sprint ou en endurance jusqu'à 4 pilotes, recalculé en direct sur le dashboard, et le Pit Crew à la voix.",
  sub='Quand s\'arrêter, <span>et avec quoi</span>',
  lead="Avant la course, il prépare ton plan : combien d'arrêts, quand, combien d'essence, qui prend le volant. Pendant la course, il le recalcule à chaque tour et te prévient quand il change. Au stand, ton Pit Crew prépare l'arrêt à la voix.",
  chips=['Le Mans Ultimate', 'Sprint et endurance', 'Jusqu\'à 4 pilotes', 'Recalculé en direct', 'Pit Crew à la voix'],
  features=[
    dict(kicker='Avant la course', h2='Ton plan, <span>tout prêt</span>', cap='inge-strategie.jpg', alt="Plan de course : pilotes, relais et arrêts",
      bullets=["<b>Qualification, sprint ou endurance</b>, seul ou jusqu'à 4 pilotes.",
               "<b>Rythme et consommation de chaque pilote</b> : les tiens mesurés sur tes séances, ceux de tes coéquipiers repris de leurs séances.",
               "<b>Essence, relais et arrêts</b> avec leur fenêtre, et le temps de conduite de chacun face au minimum imposé."]),
    dict(kicker='Pendant la course', h2='Un plan <span>qui suit la course</span>', tone='tone-black',
      paras=["À chaque tour, le plan est recalculé avec les vrais chronos et la vraie consommation du pilote au volant, la météo et les neutralisations. Sur l'écran Stratégie du dashboard, « Plan modifié » s'affiche avec la raison, et quatre tuiles suivent les pilotes : rythme, consommation, relais restants, et qui prend le volant au prochain arrêt.",
             "La pluie arrive ou la piste sèche : il te fait rentrer à la fin du tour pour les bons pneus, avec l'énergie pour finir. Une réparation ou des pneus usés passent au même arrêt que l'énergie, sans arrêt en trop."],
      radio=[("Box ce tour-ci ! Quatre pneus, pneus pluie.", "Ingénieur : pluie"), ("La fenêtre d'arrêt est ouverte.", "Ingénieur : arrêt"), ("Arrêt gratuit, on rentre sous neutralisation.", "Ingénieur : voiture de sécurité")]),
    dict(kicker='Le Pit Crew', h2='Ton arrêt <span>à la voix</span>', tone='tone-navy',
      paras=["Tu demandes, ton équipe règle le menu des stands du jeu. Tu ne lâches pas le volant.", "Après un gros choc, il te dit où la voiture est touchée et ce que tu perds (appui, suspension, crevaison), puis te propose la réparation au prochain arrêt. Si elle est trop abîmée pour continuer, il prépare l'arrêt et te rappelle au stand."],
      radio=[("Réparation complète.", "Toi : « répare tout »"), ("Changement des freins.", "Toi : « change les freins »"), ("Pressions augmentées d'un cran.", "Toi : « monte les pressions »")]),
  ],
  table=[("Jeu", "Le Mans Ultimate uniquement : le menu des stands est réglé directement dans le jeu."),
         ("Essence", "Ce que tu demandes est exactement ce qui est ajouté à l'arrêt."),
         ("Dashboard", "L'écran Stratégie du dashboard PRD PIT BOX (Pit Box Full) affiche le plan recalculé en direct."),
         ("Offre", "Pit Box Starter (gratuit) : à Spa-Francorchamps. Pit Box Full (offert aux donateurs dès un café) : les 20 circuits de LMU, et chaque nouvelle version en avant-première.")],
  next=dict(t='Ensuite : <span>Dash</span>', p="PRD PIT BOX, le tableau de bord SimHub relié à ton écurie.", page='dash', label='05 · Dash')),

# ------------------------------------------------------------------ ENGINE
dict(file='engine.html', num='07', name='Engine', title='Engine', img='engine.jpg',
  desc="Engine, module de Pit Box : profils moteur pour les bass shakers SimHub (ShakeIt), adaptés à chaque voiture.",
  sub='Profils <span>haptiques</span>',
  lead="Engine crée des profils moteur pour les bass shakers de SimHub, adaptés à chaque voiture : l'architecture du moteur, ses régimes, ses couches de vibrations. Il reconnaît la voiture et charge son profil tout seul.",
  chips=['Bass shakers', 'SimHub ShakeIt', 'Détection de la voiture', 'Réglage sur tablette'],
  features=[
    dict(kicker='Le profil moteur', h2='Chaque voiture <span>a sa voix</span>', cap='engine-spectre.jpg', alt='Engine : spectre de fréquences et couches du moteur',
      paras=["Engine part de la voiture détectée (catégorie, cylindres, architecture, régime mini et maxi) et construit les couches de vibrations du moteur."],
      bullets=["<b>Couches</b> : vilebrequin, ralenti, battement, couple, bas, moyens et hauts régimes, régime maxi, limiteur.",
               "<b>Spectre de fréquences</b> : les couches superposées, pour voir comment elles se répartissent.",
               "<b>Gain, fréquences et activation</b> réglables couche par couche.",
               "<b>Générer et exporter</b> : le profil part directement dans ShakeIt Bass Shakers."]),
    dict(kicker='En roulant', h2='Réglé <span>depuis ta tablette</span>', cap='engine.jpg', alt="Page Engine dans Pit Box",
      paras=["Les couches se règlent aussi depuis une tablette ou un téléphone du même Wi-Fi, pendant que tu roules : tu sens le résultat tout de suite."],
      bullets=["<b>Templates LMU</b> prêts à l'emploi.", "<b>Propriétés « Road »</b> pour les effets de route.", "Les profils de chaque voiture sont gardés et rechargés automatiquement."]),
  ],
  table=[("Matériel", "Un ou plusieurs bass shakers (transducteurs) branchés sur une carte son, gérés par SimHub ShakeIt."),
         ("Jeu", "Le Mans Ultimate, avec des templates prêts à l'emploi."),
         ("Sortie audio", "Le spectre peut écouter la sortie réelle de tes shakers pour vérifier le rendu.")],
  next=dict(t='Ensuite : <span>FFB Analyzer</span>', p="Ton force feedback mesuré : écrêtage, marge et couple.", page='ffb-analyzer', label='08 · FFB Analyzer')),

# ------------------------------------------------------------------ MOTION
dict(file='motion.html', num='06', name='Motion', title='Motion', img='motion.jpg',
  desc="Motion, module de Pit Box : compensation de vue sur 6 axes par OpenTrack, sur châssis fixe ou dynamique, pour synchroniser ce que tu vois avec les mouvements de ta voiture.",
  sub='Compensation <span>de vue</span>',
  lead="Motion synchronise ce que tu vois avec les mouvements de ta voiture. Il fait de la compensation de vue sur 6 axes, envoyés à OpenTrack, sur châssis fixe comme sur châssis dynamique. Sur châssis fixe, la vue s'incline dans les virages, plonge au freinage et suit le relief : tes yeux perçoivent ce que ton siège ne peut pas faire. Sur châssis dynamique, la vue compense les mouvements de la plateforme : l'image reste en accord avec ce que ton corps ressent.",
  chips=['6 axes', 'OpenTrack', 'Châssis fixe ou dynamique', 'Réglage sur tablette'],
  features=[
    dict(kicker='Châssis fixe', h2='Ta vue <span>prend vie</span>', cap='motion.jpg', alt='Motion en châssis fixe : couples Sway + Roll et Surge + Pitch',
      paras=["Sur un cockpit fixe, Motion anime la caméra du jeu : tu sens les appuis, les freinages et le relief à l'écran, comme un mouvement de tête naturel."],
      bullets=["<b>Six axes</b> : Sway, Heave, Surge, Yaw, Pitch, Roll, chacun avec son interrupteur.",
               "<b>Réglés par couples</b> : Sway + Roll dans les virages, Surge + Pitch au freinage.",
               "<b>Gain, amplitude, deadzone, smoothing</b> : chaque axe se règle finement.",
               "<b>Limites de sécurité</b> sur chaque axe."]),
    dict(kicker='Châssis dynamique', h2='Ta plateforme <span>suit la voiture</span>', cap='motion-dynamique.jpg', alt='Motion en châssis dynamique : tuiles de coordination Roll vers X et Pitch vers Z',
      paras=["Sur une plateforme à vérins, les tuiles de coordination tiennent l'inclinaison qui dure : le banking de Daytona, un dévers, une montée."],
      bullets=["<b>Roll → X</b> et <b>Pitch → Z</b>, avec gains d'entrée et de sortie.",
               "<b>Inverser</b> sur chaque axe : le sens se règle dans Pit Box.",
               "<b>Préréglages par jeu et par châssis</b> : la liste ne montre que ceux de ton matériel, rappelés automatiquement."]),
  ],
  boxes=dict(kicker='Au quotidien', h2='Sans <span>prise de tête</span>',
    groups=[[('', 'OpenTrack lancé tout seul', "Pit Box démarre OpenTrack ; sa détection des jeux lance le suivi avec le jeu."),
             ('', 'Préréglages en couleur', "Le préréglage chargé est en vert ; le bouton Enregistrer passe au rouge dès qu'un réglage change."),
             ('', 'Réglage en roulant', "Tous les axes se règlent depuis une tablette, avec une visualisation en direct de ce qui part vers OpenTrack.")]]),
  table=[("Logiciel", "OpenTrack (gratuit), configuré une fois : entrée UDP sur le port 4242, sortie freetrack. La prise en main du module guide pas à pas."),
         ("Jeu", "Le Mans Ultimate, par son suivi de tête (freetrack)."),
         ("Sens des axes", "Seul Z s'inverse dans OpenTrack ; les autres avec « Inverser » dans Pit Box.")],
  next=dict(t='Ensuite : <span>Engine</span>', p="Des profils moteur pour tes bass shakers.", page='engine', label='07 · Engine')),

# ------------------------------------------------------------------ FFB ANALYZER
dict(file='ffb-analyzer.html', num='08', name='FFB Analyzer', title='FFB Analyzer', img='ffb.jpg',
  desc="FFB Analyzer, module de Pit Box : ton force feedback mesuré tour par tour, écrêtage, marge et couple de la voiture.",
  sub='Force feedback <span>mesuré</span>',
  lead="FFB Analyzer mesure le signal de force feedback pendant que tu roules : la part du tour passée en écrêtage, la marge qui te reste, le couple de la voiture. Tu sais si ton réglage sature, et de combien.",
  chips=['Le Mans Ultimate', 'Écrêtage', 'Couple de la voiture', 'Verdict à chaque tour'],
  features=[
    dict(kicker='En direct', h2='Ton FFB, <span>tour par tour</span>', cap='ffb.jpg', alt='FFB Analyzer : signal en direct, écrêtage, niveau de référence et tours de la session',
      paras=["Le signal des 10 dernières secondes, et pour chaque tour un verdict clair."],
      bullets=["<b>Écrêtage du tour</b> : la part du temps passée au-dessus du seuil, en roulant.",
               "<b>Niveau de référence</b> : les appuis forts réels, sans les pointes isolées des vibreurs.",
               "<b>Couple voiture</b> : le couple de colonne, ramené à une valeur comparable d'une voiture à l'autre.",
               "<b>Verdict</b> : correct, à surveiller, écrêtage excessif ou marge excessive."]),
  ],
  boxes=dict(kicker='Le verdict', h2='Trois seuils, <span>pas de jargon</span>',
    groups=[[('', 'Moins de 0,5 %', "Correct : ton FFB garde ses détails."),
             ('', 'De 0,5 à 2 %', "À surveiller : le signal sature par moments."),
             ('', 'Plus de 2 %', "Écrêtage excessif : baisse la force dans le jeu.")]]),
  table=[("Ce qui est mesuré", "Le signal FFB que le jeu publie, pas le couple produit par ta base : l'écrêtage de son pilote n'est pas vu."),
         ("Jeu", "Le Mans Ultimate."),
         ("Sessions", "Chaque séance est enregistrée : tu compares tes réglages d'un jour à l'autre."),
         ("Tablette", "Une page de suivi en direct s'ouvre sur une tablette ou un téléphone du même Wi-Fi.")],
  next=dict(t='Ensuite : <span>Sélecteur volant</span>', p="Tes réglages de LMU à la molette, avec Pit Box Full.", page='selecteur', label='09 · Sélecteur volant')),

# ------------------------------------------------------------------ SÉLECTEUR VOLANT (Pit Box Full, 27/12)
dict(file='selecteur.html', num='09', name='Sélecteur volant', title='Sélecteur', img='selecteur.jpg',
  desc="Sélecteur volant, module de Pit Box Full : une molette du volant choisit le réglage de Le Mans Ultimate, une autre le change, et le dashboard PRD PIT BOX l'affiche.",
  sub='Tes réglages <span>à la molette</span>',
  lead="Une molette de ton volant choisit le réglage, une autre le change : TC, ABS, carto moteur, répartition de freinage… Le dashboard PRD PIT BOX affiche en grand le réglage choisi et sa valeur. Plus besoin d'un bouton par réglage, ni de quitter la piste des yeux.",
  chips=['Pit Box Full', 'Le Mans Ultimate', '10 réglages', 'Manette virtuelle de SimHub'],
  features=[
    dict(kicker='En piste', h2='Choisis, <span>tourne, c\'est réglé</span>', cap='selecteur.jpg', alt='Dashboard PRD PIT BOX : le Sélecteur volant affiche TC 8, ARB AVANT 10, REGEN 200 et ABS',
      paras=["La première molette passe d'un réglage à l'autre, la seconde le change d'un cran. À chaque mouvement, le dashboard affiche le réglage et sa valeur, puis chaque cran (4 → 5)."],
      bullets=["<b>Dix réglages</b> : TC, TC CUT, TC SLIP, ABS, carto moteur, récupération, frein moteur, barres antiroulis avant et arrière, répartition de freinage.",
               "<b>La vraie valeur</b>, lue dans le jeu : « — » quand la voiture n'a pas ce réglage."]),
    dict(kicker='Dans Pit Box', h2='Ta molette, <span>tes réglages</span>', cap='selecteur-page.jpg', alt='Page Sélecteur volant de Pit Box : molette de choix, aperçu du dashboard, molette de réglage et les 12 positions',
      paras=["La page du Sélecteur montre ta molette de choix et ses positions, l'aperçu du dashboard et la molette de réglage. Tu l'essaies hors piste : tourne tes molettes, le dashboard suit."],
      bullets=["<b>Tes positions</b> : déjà remplies, dans l'ordre que tu veux.",
               "<b>Pit Box fait le reste</b> : état du jeu, de la manette virtuelle et des touches de LMU, d'un coup d'œil."]),
  ],
  boxes=dict(kicker='Mise en place', h2='Rien <span>à régler à la main</span>',
    groups=[[('1', 'Tes molettes', "Dans Pit Box, tu choisis la molette qui sélectionne et les commandes − / + qui changent la valeur."),
             ('2', 'Les touches de LMU', "Pit Box relie lui-même les touches du jeu à la manette virtuelle de SimHub : ni vJoy, ni Control Mapper. Il le fait jeu fermé, après une copie de tes réglages."),
             ('3', 'Retour en arrière', "Un clic remet tes touches de LMU exactement comme avant.")]]),
  table=[("Version", "Pit Box Full, offert aux donateurs."),
         ("Jeu", "Le Mans Ultimate."),
         ("SimHub", "9.13.15 ou plus récent : la manette virtuelle de SimHub remplace vJoy."),
         ("Première fois", "LMU ne donne l'identifiant de la manette qu'une fois lancé : Pit Box te demande de lancer le jeu puis de le quitter, et termine seul."),
         ("Affichage", "Sur le dashboard PRD PIT BOX, écran Course.")],
  next=dict(t='Retour <span>à Pit Box</span>', p="Les neuf modules, la vidéo et l'installation.", page='accueil', label='Accueil')),

# ------------------------------------------------------------------ DASH
dict(file='dash.html', num='05', name='Dash', title='Dash', img='dash.jpg',
  desc="Dash, module de Pit Box : PRD PIT BOX, le tableau de bord SimHub relié à ton ingénieur et à ton Pit Crew.",
  sub='Le tableau <span>de bord</span>',
  lead="PRD PIT BOX, le tableau de bord SimHub pensé pour Pit Box : il affiche la bonne information au bon moment, du démarrage à l'arrêt aux stands.",
  chips=['SimHub', 'Sept écrans', 'Changement automatique', 'Pit Box Full'],
  showcase=dict(kicker='Le dashboard de Pit Box', h2='PRD PIT BOX <span>complète ton écurie</span>',
    paras=["Ce que ton ingénieur et ton Pit Crew te disent à la radio, tu le retrouves sous les yeux. Des écrans qui se succèdent tout seuls : au démarrage, en piste, aux stands. La carte du circuit avec toutes les voitures et le classement de ta catégorie. Et après un choc, l'état de ta voiture vue de dessus, zone par zone.",
           "Démarrage et Course fonctionnent avec tous les jeux. Coaching, Ingénieur, Carte et Pit Crew sont faits pour Le Mans Ultimate."],
    get="Inclus dans Pit Box Full, offert aux donateurs. Dans le plugin, la page Dash le télécharge et l'installe d'un clic, sans repasser par ce site.",
    url='https://buymeacoffee.com/speedcaradh', btn='Obtenir Pit Box Full',
    main=dict(name='Course', img='course.jpg', tag='Tous les jeux',
      desc="Rapport, delta, pneus zone par zone, essence et objectif de consommation, et les messages de ton ingénieur. Tout ce qu'il faut en piste, d'un coup d'œil."),
    screens=[
      dict(name='Démarrage', img='demarrage.jpg', tag='Tous les jeux',
        desc="Le jeu détecté, ta licence et ce qu'il reste à faire : contact, démarrage, c'est parti."),
      dict(name='Coaching', img='performance.jpg', tag='LMU',
        desc="Ton tour face à la référence, virage par virage, et le conseil du coach pour le prochain virage."),
      dict(name='Ingénieur', img='ingenieur.jpg', tag='LMU',
        desc="La stratégie en direct : carburant, énergie, fenêtre d'arrêt, plan recommandé et état des pneus."),
      dict(name='Pit Crew', img='pit-crew.jpg', tag='LMU',
        desc="Dans la voie des stands : l'arrêt en cours étape par étape, le chrono, et ta position à la sortie."),
      dict(name='État de la voiture', img='etat-voiture.jpg', tag='LMU',
        desc="Après un choc, ta voiture vue de dessus : les zones touchées, la crevaison, et le temps de réparation estimé."),
    ]),
  # Seul PRD PIT BOX est présenté (Pat, 19/12) : les six anciens modèles ont été retirés du site.
  features=[],
  table=[("PRD PIT BOX", "Pit Box Full : dans le plugin, page Dash, bouton « Télécharger et installer »."),
         ("Écrans", "Un écran de PC, un écran secondaire, une tablette ou un écran de volant reconnu par SimHub.")],
  next=dict(t='Ensuite : <span>Motion</span>', p="Côté matériel : les mouvements de ta voiture à l'écran ou sur ta plateforme.", page='motion', label='06 · Motion')),
]

for p in PAGES:
    page(p)

# Télémétrie (7/12) : la page n'existe plus, elle renvoie vers l'ingénieur performance.
open(f"{OUT}/telemetrie.html", 'w', encoding='utf-8').write('''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Ingénieur performance · Pit Box · Pure Racing FX</title>
<meta http-equiv="refresh" content="0; url=training.html">
<link rel="canonical" href="training.html">
</head>
<body>
<p>La télémétrie fait maintenant partie de l'<a href="training.html">ingénieur performance</a>.</p>
</body>
</html>
''')
print('ok', len(PAGES))
