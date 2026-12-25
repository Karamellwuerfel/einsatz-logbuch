# Erzeugt die HTML-Seiten mit gemeinsamem Kopf und Fuß: python3 build.py
from pathlib import Path
HERE = Path(__file__).parent
STORE = 'https://apps.apple.com/de/app/id1663958236'
PLAY = 'https://play.google.com/store/apps/details?id=de.philippdalheimer.rd_einsatzcodes_rlp'
MAIL = 'info@dalheimer-it.de'

# Vorschaubild und Adressen für geteilte Links müssen absolut sein.
BASE = 'https://einsatz-logbuch.dalheimer-it.de/'

def page(file, title, body, desc):
    url = BASE + ('' if file == 'index.html' else file)
    (HERE / file).write_text(f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Einsatz-Logbuch">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dein Einsatz-Logbuch für Feuerwehr, Rettungsdienst und Polizei">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="nav">
  <a class="brand" href="index.html"><img src="img/icon.png" alt="">Einsatz-Logbuch</a>
  <nav><a href="index.html#funktionen">Funktionen</a><a href="index.html#daten">Deine Daten</a><a href="index.html#preise">Premium</a><a href="support.html">Support</a></nav>
  <a class="nav-cta" href="index.html#laden">App laden</a>
</header>
<main>
{body}
</main>
<footer><div class="wrap">
  <a class="brand" href="index.html"><img src="img/icon.png" alt="">Einsatz-Logbuch</a>
  <a href="index.html#faq">Häufige Fragen</a><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><a href="support.html">Support</a>
  <p>Private App, kein offizielles Angebot einer Behörde, Leitstelle oder Hilfsorganisation.<br>Apple, das Apple-Logo und App Store sind Marken von Apple Inc. Google Play und das Google Play-Logo sind Marken von Google LLC.</p>
</div></footer>
</body>
</html>
''', encoding='utf-8')

def phone(name, alt, caption='', cls=''):
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return (f'<figure class="{cls}"><div class="phone">'
            f'<img class="screen" src="img/{name}.webp" alt="{alt}" width="920" height="2000">'
            f'<img class="frame" src="img/rahmen.png" alt="" width="1350" height="2760"></div>{cap}</figure>')

def icon(path):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>'

LOCK = 'M7 11V8a5 5 0 0 1 10 0v3M5 11h14v10H5z'
PEN = 'M4 20h4L19 9l-4-4L4 16zM13 7l4 4'

# Liegt ein langer Screenshot unter img/statistik-lang.*, wird er genommen.
LONG = next((f.name for f in sorted((HERE / 'img').glob('statistik-lang.*'))), 'statistik.webp')
OSM = 'Karte: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>-Mitwirkende'
COLORS = [('orange','Orange','#ff4a26'),('rot','Rot','#b02c20'),('blau','Blau','#00387a'),('gruen','Grün','#005244'),('lila','Lila','#673ab7'),('anthrazit','Anthrazit','#303841')]
radios = ''.join(f'<input type="radio" name="farbe" id="c{i}" aria-label="{n}"{" checked" if i==1 else ""}>' for i,(k,n,h) in enumerate(COLORS,1))
swatches = ''.join(f'<label for="c{i}" style="background:{h}" title="{n}"></label>' for i,(k,n,h) in enumerate(COLORS,1))
# Ein Rahmen für alle Farben: Nur der Bildschirminhalt wird übergeblendet.
screens = ''.join(f'<img class="screen s{i}" src="img/einsatz-{k}.webp" alt="Einsatz-Ansicht in {n}" width="920" height="2000">' for i,(k,n,h) in enumerate(COLORS,1))
names = ''.join(f'<span class="s{i}">{n}</span>' for i,(k,n,h) in enumerate(COLORS,1))
shots = f'<figure><div class="phone">{screens}<img class="frame" src="img/rahmen.png" alt="" width="1350" height="2760"></div><figcaption>{names}</figcaption></figure>'

buttons = f'<p class="stores"><a class="badge" href="{STORE}"><img src="img/app-store-badge.svg" alt="Laden im App Store" width="144" height="48"></a><a class="badge" href="{PLAY}"><img src="img/google-play-badge.svg" alt="Jetzt bei Google Play" width="162" height="48"></a></p>'
ORGS = [('Rettungsdienst','Kennziffern, Vitalwerte und Protokoll beisammen.'),
        ('Feuerwehr','Stichwort, Zeiten und Einsatzort festhalten.'),
        ('Polizei','Notieren, was du dir selbst merken willst.'),
        ('First Responder','Den Alarm erfassen, solange er frisch ist.'),
        ('Hilfsorganisationen','Sanitätsdienst, Bereitschaft, Wasserrettung.')]
orgs = ''.join(f'<li><b>{n}</b>{t}</li>' for n,t in ORGS)

page('index.html', 'Einsatz-Logbuch – dein persönliches Logbuch für jeden Einsatz', f'''
<section class="hero"><div class="wrap">
  <div class="hero-text" id="laden">
    <h1>Was war das <span>noch mal für ein</span> Einsatz?</h1>
    <p class="lead">Dein persönliches Logbuch für jeden Einsatz. Zeiten, Ort, Notizen und das, was du dir merken willst, an einer Stelle.</p>
    {buttons}
    <p class="muted small">Für iOS und Android. Grundfunktionen kostenlos, Extras mit <a href="#preise">Premium</a>.</p>
    <ul class="points">
      <li><i>{icon(PEN)}</i><div><b>Ein Titel reicht</b>In Sekunden erfasst</div></li>
      <li><i>{icon(LOCK)}</i><div><b>Ohne Konto</b>Dein Logbuch bleibt bei dir</div></li>
    </ul>
  </div>
  <div class="hero-art">
    {phone('einsatzdetails', 'Detailansicht eines Einsatzes', cls='back')}
    {phone('logbuch', 'Logbuch mit den letzten Einsätzen', cls='front')}
  </div>
</div></section>

<section class="wrap"><ul class="orgs">{orgs}</ul></section>

<section class="wrap" id="funktionen">
  <h2 class="big">Alles rund um <span>deinen Einsatz</span></h2>
  <div class="bento">
    <article class="card blue span7 side">
      <div><h3>Titel oder Kennziffer, fertig</h3>
      <p>Ein Titel reicht. Arbeitet ihr mit Kennziffern, hinterlegst du einmal, was sie bedeuten, und siehst beim Tippen den Klartext.</p>
      <p>Läuft der Einsatz noch, hält die App die Zeit mit. Nutzt ihr DIVERA 24/7, kannst du einen laufenden Alarm per Knopfdruck als Einsatz übernehmen.</p></div>
      {phone('einsatz', 'Neuen Einsatz mit Kennziffern erfassen')}
    </article>
    <article class="card span5 crop">
      <h3>Alles beisammen</h3>
      <p>Einsatzort, Dauer, Einsatz-Reflexion, Tags, bis zu fünf Bilder als Anhang und bei Bedarf Vitalwerte.</p>
      {phone('einsatzdetails', 'Detailansicht mit Einsatzort, Dauer, Protokoll und Vitalwerten')}
    </article>
    <article class="card span5 crop">
      <h3>Wiederfinden statt grübeln</h3>
      <p>Suche nach Kennziffer, Text oder Datum und filtere nach Jahr, Monat und Tags.</p>
      {phone('filter', 'Logbuch nach Jahr, Monat und Tags filtern')}
    </article>
    <article class="card tint span7 crop">
      <h3>Wo warst du unterwegs?</h3>
      <p>Alle Einsätze mit Standort auf einer Karte, gebündelt oder als Heatmap.</p>
      <div class="duo">{phone('karte', 'Einsätze auf der Karte')}{phone('karte-heatmap', 'Heatmap der Einsatzorte')}</div>
      <p class="credit">{OSM}</p>
    </article>
    <article class="card dark span12 side">
      <div><h3>Kurz nachdenken, solange es frisch ist</h3>
      <p>Was lief gut, was war schwierig, was nimmst du mit? Die Reflexion liegt direkt beim Einsatz.</p>
      <p>Hell oder dunkel: Die App folgt auf Wunsch deinem Gerät.</p></div>
      <div class="duo">{phone('details-hell', 'Reflexion, Bilder und Tags im hellen Design')}{phone('details-dunkel', 'Reflexion, Bilder und Tags im dunklen Design')}</div>
    </article>
  </div>
</section>

<section class="stat-scroll"><div class="stat-stick"><div class="wrap split">
  <div>
    <h2 class="big">Dein Jahr <span>in Zahlen</span></h2>
    <p class="lead">Wie viele Einsätze, welcher Monat war der vollste, wie oft nachts.</p>
  </div>
  <figure><div class="phone">
    <div class="viewport"><img src="img/{LONG}" alt="Statistik mit Einsätzen je Monat"></div>
    <div class="bar top" style="background-image:url(img/{LONG})"></div><div class="bar bottom" style="background-image:url(img/{LONG})"></div>
    <img class="frame" src="img/rahmen.png" alt="" width="1350" height="2760">
  </div></figure>
</div></div></section>

<section class="slab"><div class="wrap">
  <h2 class="big">Meilensteine <span>zum Teilen</span></h2>
  <p class="lead">Für deine Einsätze gibt es Awards, die du als Karte teilen kannst.</p>
  <div class="fan two">
    {phone('awards', 'Übersicht der Jahres-Awards')}
    {phone('award-karte', 'Award-Karte für 50 Einsätze')}
  </div>
</div></section>

<section class="color-scroll"><div class="color-stick"><div class="wrap split colors">
  {radios}
  <div>
    <h2 class="big">Deine <span>Farbe</span></h2>
    <p class="lead">Such dir aus, wie deine App aussehen soll.</p>
    <div class="swatches">{swatches}</div>
  </div>
  <div class="shots">{shots}</div>
</div></div></section>
<script src="farben.js"></script>
<script src="bewegung.js"></script>

<section class="wrap" id="daten">
  <h2 class="big">Deine Einsätze <span>bleiben auf</span> deinem <span>Gerät</span></h2>
  <div class="facts">
    <div><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="8" r="4"/><path d="M3 21a7 7 0 0 1 11-5.7"/><path d="m16 16 5 5m0-5-5 5"/></svg><h3>Kein Konto</h3><p>Keine Anmeldung, keine E-Mail-Adresse, kein Passwort. App öffnen und loslegen.</p></div>
    <div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 18h10a4 4 0 0 0 .8-7.9A6 6 0 0 0 6.3 9.6 4.2 4.2 0 0 0 7 18z"/><path d="m3 3 18 18"/></svg><h3>Keine Cloud</h3><p>Dein Logbuch liegt auf deinem Gerät. Es gibt keinen Server von uns, auf den es hochgeladen wird.</p></div>
    <div><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg><h3>Dein Backup</h3><p>Eine Datei, auf Wunsch mit Passwort. Du entscheidest, wo du sie ablegst.</p></div>
  </div>
  <p class="muted text">Für manches braucht die App das Internet, zum Beispiel für die Karte oder wenn du uns Feedback schickst. Welche Daten dabei verschickt werden, steht in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
</section>

<section class="wrap" id="preise">
  <h2 class="big">Kostenlos <span>oder Premium</span></h2>
  <table class="compare">
    <thead><tr><th scope="col"><span class="sr">Funktion</span></th><th scope="col">Kostenlos</th><th scope="col">Premium<small>Abo</small></th></tr></thead>
      <tbody>
        <tr class="group"><th scope="rowgroup">Immer dabei</th><td></td><td></td></tr>
        <tr><th scope="row">Einsätze festhalten<small>Mit Titel oder Kennziffern</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Logbuch und Karte<small>Als Liste oder nach Ort</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Statistik<small>Dein Jahr auf einen Blick</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Backup<small>Erstellen und wiederherstellen</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Geteilte Einsätze<small>Von anderen übernehmen</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Einsatz-Export<small>Einen oder mehrere Einsätze als PDF</small></th><td><i class="yes"></i><span class="sr">enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
      </tbody>
      <tbody>
        <tr class="group"><th scope="rowgroup">Mehr mit Premium</th><td></td><td></td></tr>
        <tr><th scope="row">Einsatzzeiten<small>Laufen während des Einsatzes mit</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Protokoll-Notizen<small>Den Ablauf ausführlich festhalten</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Bilder<small>Bis zu fünf je Einsatz</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Suche und Filter<small>Im Logbuch und in der Statistik</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">Statistik-Export<small>Deine Statistik als PDF</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
        <tr><th scope="row">DIVERA 24/7<small>Laufenden Alarm per Knopfdruck übernehmen</small></th><td><i class="no"></i><span class="sr">nicht enthalten</span></td><td><i class="yes"></i><span class="sr">enthalten</span></td></tr>
      </tbody>
  </table>
  <p class="muted small">Preise und Testzeitraum findest du in der App und im jeweiligen Store.</p>
</section>

<section class="wrap split faq" id="faq">
  <h2 class="big">Häufige <span>Fragen</span></h2>
  <div>
  <h3 class="faq-group">Kosten und Start</h3>
  <details name="faq"><summary>Kostet die App etwas?</summary><p>Nein, die Grundfunktionen sind kostenlos. Premium ist ein freiwilliges Abo für Extras, siehe <a href="#preise">Vergleich</a>.</p></details>
  <details name="faq"><summary>Brauche ich ein Konto?</summary><p>Nein. App laden, öffnen und den ersten Einsatz anlegen.</p></details>
  <details name="faq"><summary>Für wen ist die App gedacht?</summary><p>Für Einsatzkräfte bei Feuerwehr, Rettungsdienst, Polizei, als First Responder oder in Hilfsorganisationen, im Ehrenamt wie im Beruf.</p></details>
  <details name="faq"><summary>Sind schon Kennziffer-Übersetzungen vorhanden?</summary><p>Nein. Kennziffern sind je nach Region und Organisation verschieden, deshalb legst du deine eigenen in den Einstellungen unter „Kennziffern übersetzen“ an. Du kannst Einsätze auch nur mit einem Titel speichern.</p></details>
  <details name="faq"><summary>Ist das ein offizielles Dokumentationssystem?</summary><p>Nein. Die App ist dein privates Logbuch und ersetzt weder das Einsatzprotokoll noch die Dokumentation deiner Organisation.</p></details>
  <h3 class="faq-group">Daten und Sicherheit</h3>
  <details name="faq"><summary>Funktioniert die App ohne Internet?</summary><p>Ja, Einsätze kannst du ohne Netz anlegen und lesen. Karte, Adresssuche, DIVERA 24/7 und Feedback brauchen eine Verbindung.</p></details>
  <details name="faq"><summary>Kann ich die App sperren?</summary><p>Ja. Mit der App-Sperre öffnet sie sich erst nach Face ID, Fingerabdruck oder Gerätecode.</p></details>
  <details name="faq"><summary>Was passiert, wenn ich mein Handy wechsle?</summary><p>Deine Einsätze ziehst du per Backup um: auf dem alten Gerät erstellen, auf dem neuen wiederherstellen.</p></details>
  <details name="faq"><summary>Kann ich einen Einsatz weitergeben?</summary><p>Ja, als Datei oder PDF. Prüfe vorher, was enthalten ist. Für das, was du weitergibst, bist du selbst verantwortlich.</p></details>
  <h3 class="faq-group">Premium</h3>
  <details name="faq"><summary>Was passiert, wenn Premium endet?</summary><p>Deine Einträge bleiben erhalten. Protokolle und Bilder kannst du weiter ansehen, aber keine neuen mehr hinzufügen.</p></details>
  <details name="faq"><summary>Wie kündige ich Premium?</summary><p>In der Abo-Verwaltung deines Kontos im App Store oder bei Google Play.</p></details>
  </div>
</section>

<section class="wrap"><div class="cta">
  <h2 class="big">Halte den nächsten Einsatz fest</h2>
  <p class="muted">Kostenlos und ohne Konto.</p>
  {buttons}
</div></section>
''', 'Persönliches Einsatz-Logbuch für Rettungsdienst, Feuerwehr, Polizei, First Responder und Hilfsorganisationen.')

page('impressum.html', 'Impressum – Einsatz-Logbuch', f'''
<div class="wrap doc">
<h1>Impressum</h1>
<div class="card imprint">
  <h2>Angaben gemäß § 5 DDG</h2>
  <p>Philipp Dalheimer<br>Entwicklung und Webdesign<br>Mölschbacher Str. 1<br>66482 Zweibrücken</p>
  <p>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
</div>
<h2>Verantwortlich für den Inhalt gemäß § 18 Abs. 2 MStV</h2>
<p>Philipp Dalheimer, Anschrift wie oben</p>
<h2>Haftung für Inhalte</h2>
<p>Die Inhalte dieser Website werden sorgfältig erstellt. Für Richtigkeit, Vollständigkeit und Aktualität übernehme ich keine Gewähr.</p>
<p>Einsatz-Logbuch ist ein privates Logbuch. Die App ersetzt weder das Einsatzprotokoll noch die Dokumentation einer Behörde, Leitstelle oder Hilfsorganisation.</p>
<h2>Haftung für Links</h2>
<p>Diese Website enthält Links zu externen Seiten. Auf deren Inhalte habe ich keinen Einfluss, verantwortlich ist der jeweilige Anbieter. Wird mir eine Rechtsverletzung bekannt, entferne ich den Link.</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Ich bin nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Urheberrecht und Marken</h2>
<p>Texte und Bilder dieser Website unterliegen dem deutschen Urheberrecht. Apple, das Apple-Logo und App Store sind Marken von Apple Inc. Google Play und das Google Play-Logo sind Marken von Google LLC.</p>
</div>''', 'Impressum der App Einsatz-Logbuch.')

page('support.html', 'Support – Einsatz-Logbuch', f'''
<div class="wrap doc">
<h1>Wie kann ich helfen?</h1>
<p class="intro">Frage, Fehler oder Wunsch: Schreib mir. Hinter der App steht kein Callcenter, deine Nachricht landet direkt bei mir.</p>
<div class="contact">
  <div class="card">
    <h2>Direkt aus der App</h2>
    <p>Der schnellste Weg. App-Version und Gerät werden gleich mitgeschickt.</p>
    <p class="path">Einstellungen → Feedback &amp; Kontakt</p>
  </div>
  <div class="card">
    <h2>Per E-Mail</h2>
    <p>Wenn die App nicht startet oder du lieber vom Rechner schreibst.</p>
    <p><a class="button" href="mailto:{MAIL}?subject=Einsatz-Logbuch">{MAIL}</a></p>
  </div>
</div>

<h2>Schnelle Hilfe</h2>
<div class="faq">
  <details name="help"><summary>Wie sichere ich meine Einsätze?</summary><p>Öffne <b>Einstellungen</b>, dann <b>Backup erstellen</b>. Lege die Datei an einem sicheren Ort ab, nicht nur auf demselben Handy.</p></details>
  <details name="help"><summary>Wie ziehe ich auf ein neues Handy um?</summary><p>Erstelle auf dem alten Gerät ein Backup, übertrage die Datei und wähle auf dem neuen Gerät <b>Einstellungen</b>, dann <b>Backup wiederherstellen</b>.</p></details>
  <details name="help"><summary>Premium wird nicht angezeigt. Was tun?</summary><p>Prüfe, ob du im Store mit demselben Konto angemeldet bist wie beim Kauf. Öffne dann <b>Einstellungen</b>, <b>Abonnement verwalten</b> und stelle den Kauf wieder her.</p></details>
  <details name="help"><summary>Wie kündige ich Premium?</summary><p>In der Abo-Verwaltung deines Kontos im App Store oder bei Google Play. Das Löschen der App beendet das Abo nicht.</p></details>
  <details name="help"><summary>Wo lege ich meine Kennziffern an?</summary><p>Unter <b>Einstellungen</b>, dann <b>Kennziffern übersetzen</b>.</p></details>
</div>

<h2>So kann ich einen Fehler schnell beheben</h2>
<ul class="steps">
  <li><b>Was wolltest du tun?</b> Zum Beispiel: ein Backup wiederherstellen.</li>
  <li><b>Was ist passiert?</b> Am besten mit dem Wortlaut der Fehlermeldung oder einem Screenshot.</li>
  <li><b>Womit?</b> Gerät und App-Version, falls du per E-Mail schreibst. Die Version steht unten in den Einstellungen.</li>
</ul>
<p class="muted">Schick bitte keine Daten von Betroffenen mit, auch nicht auf Screenshots.</p>
</div>''', 'Hilfe und Kontakt zur App Einsatz-Logbuch.')

page('datenschutz.html', 'Datenschutz – Einsatz-Logbuch', (HERE / 'datenschutz.inc').read_text(encoding='utf-8'), 'Datenschutzerklärung der App Einsatz-Logbuch und dieser Website.')
