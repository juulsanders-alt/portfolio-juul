# Bouwt cv/juul-sanders-cv-{nl,en,de}.pdf (A4, één pagina) uit één inhoudsbestand.
# Gebruik: python -I build/make_cv.py   (vanuit de map portfolio-website)
import os, subprocess, tempfile, shutil, html, io
import segno

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'cv')
QR_DIR = os.path.join(ROOT, 'qr')
SITE = 'https://juulsanders-alt.github.io/portfolio-juul/'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

C = {
 'nl': dict(
  title='Cv Juul Sanders', role='Horeca-allrounder', place='Eindhoven, Nederland',
  site_label='Portfolio', avail_h='Beschikbaar voor stage',
  avail=[('Periode', '8 februari – 19 juni 2027'), ('Uren', '722 (19 weken × 38 uur)'), ('Afdeling', 'Keuken, bediening, housekeeping of front office'), ('Waar', 'Hotel of restaurant, in Nederland of het buitenland')],
  profile_h='Profiel',
  profile='Negentien jaar, Nederlands kampioen koken (vmbo, 2024) en sinds mijn dertiende in de keuken van het restaurant van mijn vader, tot 400 couverts per dag. Gespecialiseerd in patisserie tijdens mijn stage bij Beyond. Doelgericht, doorzetter, vriendelijk; ik werk hard, vraag door en houd de sfeer goed.',
  exp_h='Ervaring',
  exp=[
   ("d'n Kleine Dommel, Nuenen", 'Kok, sinds dit jaar met leidinggevende taak', '2020 – heden', 'Kindvriendelijk restaurant met volle kaart en pannenkoeken. Mise-en-place, warme en koude keuken, uitgifte tot 400 couverts op een drukke dag. Ook bediening en reserveringen (Zenchef).'),
   ('Schoolhotel De Rooi Pannen, Eindhoven', 'Manager: restaurant, ontbijt, banqueting en housekeeping', '2026 – heden', 'Eigen diensten draaien met draaiboek, team en gasten, als onderdeel van leerjaar 3.'),
   ('Beyond, patisserie', 'Stage patisserie', 'Leerjaar 2, 2025 – 2026', 'Taarten, entremets, macarons en petits fours.'),
   ('NK Koken, vmbo', 'Eerste plaats', '2024', 'Driegangenmenu binnen een vaste tijd, beoordeeld door een jury. Landelijke titel.'),
  ],
  edu_h='Opleiding',
  edu=[('Horeca Ondernemer/Manager, mbo niveau 4', 'De Rooi Pannen, Eindhoven', '2024 – heden, leerjaar 3'), ('Vmbo', 'Diploma', '2024')],
  skills_h='Vaardigheden',
  skills=['Mise-en-place en uitgifte in hoog tempo', 'Patisserie: taarten, macarons, petits fours', 'Werken volgens de hygiënecode (HACCP)', 'Leidinggeven aan een team', 'Bediening en gastcontact', 'Zenchef, bonnenschermen, Horeko'],
  lang_h='Talen', langs=[('Nederlands', 'moedertaal'), ('Engels', 'bijna vloeiend'), ('Duits', 'basis, in opbouw')],
  cert_h="Diploma's", certs=['Sociale Hygiëne', 'Hygiënecode horeca (HACCP)', 'Rijbewijs B'],
  other_h='Buiten de keuken', other='Sport en fitness. Thuis kook en bak ik gewoon verder.',
  qr='Scan voor mijn portfolio met foto\u2019s',
 ),
 'en': dict(
  title='CV Juul Sanders', role='Hospitality all-rounder', place='Eindhoven, the Netherlands',
  site_label='Portfolio', avail_h='Available for an internship',
  avail=[('Period', '8 February – 19 June 2027'), ('Hours', '722 (19 weeks × 38 hours)'), ('Department', 'Kitchen, service, housekeeping or front office'), ('Where', 'Hotel or restaurant, in the Netherlands or abroad')],
  profile_h='Profile',
  profile='Nineteen, Dutch national cooking champion (vocational level, 2024) and in the kitchen of my father\u2019s restaurant since I was thirteen, up to 400 covers a day. Specialised in pastry during my internship at Beyond. Goal-oriented, persistent, friendly; I work hard, ask questions and keep the mood good.',
  exp_h='Experience',
  exp=[
   ("d'n Kleine Dommel, Nuenen (NL)", 'Cook, with a supervising role since this year', '2020 – present', 'Family restaurant with a full menu and pancakes. Mise en place, hot and cold kitchen, the pass for up to 400 covers on a busy day. Also service and reservations (Zenchef).'),
   ('De Rooi Pannen school hotel, Eindhoven', 'Manager: restaurant, breakfast, banqueting and housekeeping', '2026 – present', 'Running my own shifts with a plan, a team and real guests, as part of year 3.'),
   ('Beyond, pastry shop', 'Pastry internship', 'Year 2, 2025 – 2026', 'Cakes, entremets, macarons and petits fours.'),
   ('Dutch national cooking championship, vmbo', 'First place', '2024', 'A three-course menu within a set time, judged by a jury. National title.'),
  ],
  edu_h='Education',
  edu=[('Hospitality Entrepreneur/Manager, vocational level 4', 'De Rooi Pannen, Eindhoven', '2024 – present, year 3'), ('Pre-vocational secondary school (vmbo)', 'Diploma', '2024')],
  skills_h='Skills',
  skills=['Mise en place and the pass at high volume', 'Pastry: cakes, macarons, petits fours', 'Working to the hygiene code (HACCP)', 'Leading a team', 'Service and guest contact', 'Zenchef, kitchen display screens, Horeko'],
  lang_h='Languages', langs=[('Dutch', 'native'), ('English', 'nearly fluent'), ('German', 'basic, improving')],
  cert_h='Certificates', certs=['Social Hygiene (alcohol service, NL)', 'Hospitality hygiene code (HACCP)', 'Driving licence B'],
  other_h='Outside the kitchen', other='Sports and the gym. At home I just keep cooking and baking.',
  qr='Scan for my portfolio with photos',
 ),
 'de': dict(
  title='Lebenslauf Juul Sanders', role='Allrounder in der Gastronomie', place='Eindhoven, Niederlande',
  site_label='Portfolio', avail_h='Verfügbar für ein Praktikum',
  avail=[('Zeitraum', '8. Februar – 19. Juni 2027'), ('Stunden', '722 (19 Wochen × 38 Stunden)'), ('Abteilung', 'Küche, Service, Housekeeping oder Rezeption'), ('Wo', 'Hotel oder Restaurant, In- und Ausland')],
  profile_h='Profil',
  profile='Neunzehn Jahre, niederländischer Meister im Kochen (Berufsschule, 2024) und seit meinem dreizehnten Lebensjahr in der Küche des Restaurants meines Vaters, bis zu 400 Gedecke am Tag. Spezialisiert auf Patisserie während meines Praktikums bei Beyond. Zielstrebig, ausdauernd, freundlich; ich arbeite hart, frage nach und sorge für gute Stimmung.',
  exp_h='Erfahrung',
  exp=[
   ("d'n Kleine Dommel, Nuenen (NL)", 'Koch, seit diesem Jahr mit Leitungsaufgabe', '2020 – heute', 'Familienfreundliches Restaurant mit voller Karte und Pfannkuchen. Mise en place, warme und kalte Küche, Pass für bis zu 400 Gedecke an vollen Tagen. Auch Service und Reservierungen (Zenchef).'),
   ('Schulhotel De Rooi Pannen, Eindhoven', 'Manager: Restaurant, Frühstück, Bankett und Housekeeping', '2026 – heute', 'Eigene Schichten mit Ablaufplan, Team und echten Gästen, als Teil des 3. Ausbildungsjahres.'),
   ('Beyond, Patisserie', 'Praktikum Patisserie', '2. Lehrjahr, 2025 – 2026', 'Torten, Entremets, Macarons und Petits Fours.'),
   ('Niederländische Meisterschaft im Kochen, vmbo', 'Erster Platz', '2024', 'Drei-Gänge-Menü in vorgegebener Zeit, bewertet von einer Jury. Nationaler Titel.'),
  ],
  edu_h='Ausbildung',
  edu=[('Gastronomie-Unternehmer/Manager, Berufsausbildung Niveau 4', 'De Rooi Pannen, Eindhoven', '2024 – heute, 3. Lehrjahr'), ('Mittlere Reife (vmbo)', 'Abschluss', '2024')],
  skills_h='Fähigkeiten',
  skills=['Mise en place und Pass bei hohem Tempo', 'Patisserie: Torten, Macarons, Petits Fours', 'Arbeiten nach dem Hygienekodex (HACCP)', 'Ein Team führen', 'Service und Gästekontakt', 'Zenchef, Bonbildschirme, Horeko'],
  lang_h='Sprachen', langs=[('Niederländisch', 'Muttersprache'), ('Englisch', 'fast fließend'), ('Deutsch', 'Grundkenntnisse, im Aufbau')],
  cert_h='Nachweise', certs=['Sozialhygiene (Alkoholausschank, NL)', 'Hygienekodex Gastronomie (HACCP)', 'Führerschein B'],
  other_h='Außerhalb der Küche', other='Sport und Fitness. Zu Hause koche und backe ich einfach weiter.',
  qr='Scan: mein Portfolio mit Fotos',
 ),
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { width: 210mm; height: 297mm; padding: 12mm 16mm 8mm; font-family: 'Instrument Sans', Arial, sans-serif; font-size: 9.3pt; line-height: 1.33; color: #1b1a17; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3 { font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; margin: 0; }
h1 { font-size: 34pt; line-height: .95; letter-spacing: -.01em; }
h2 { font-size: 14pt; margin: 0 0 3mm; color: #7a1d2a; }
h3 { font-size: 11.5pt; line-height: 1.15; }
p, ul { margin: 0; } ul { padding: 0; list-style: none; }
.stripe { display: flex; height: 5mm; overflow: hidden; margin: 0 0 5mm; }
.stripe span { flex: 0 0 7mm; background: #e6e5e0; } .stripe span:nth-child(odd) { background: #7a1d2a; }
.head { display: flex; justify-content: space-between; align-items: flex-end; gap: 8mm; margin-bottom: 6mm; }
.head .who p { margin-top: 2mm; }
.head .contact { text-align: right; font-size: 9pt; }
.head .contact a { color: inherit; text-decoration: none; }
.cols { display: grid; grid-template-columns: 1fr 58mm; gap: 8mm; }
section { margin-bottom: 4.5mm; }
.exp li { margin-bottom: 3.2mm; }
.exp .top { display: flex; justify-content: space-between; gap: 4mm; align-items: baseline; }
.exp .when { color: #5d5a54; font-size: 8.6pt; white-space: nowrap; }
.exp .what { font-weight: 600; }
.side { background: #f1f1ee; padding: 5mm; }
.side section:last-child { margin-bottom: 0; }
.side li { padding: .3mm 0; }
.kv li { display: flex; justify-content: space-between; gap: 3mm; }
.kv li span:last-child { text-align: right; }
.avail { background: #7a1d2a; color: #f1f1ee; padding: 4.5mm 5mm; margin-bottom: 5mm; }
.avail h2 { color: #f1f1ee; margin-bottom: 2mm; }
.avail .kv li span:first-child { opacity: .8; }
.qr { display: flex; gap: 4mm; align-items: center; margin-top: 3mm; font-size: 8.6pt; color: #5d5a54; }
.qr svg { width: 20mm; height: 20mm; flex: none; }
.side { padding: 4mm 5mm; }
.edu li { margin-bottom: 2mm; }
.muted { color: #5d5a54; }
"""

def esc(s): return html.escape(s, quote=False)

def qr_svg():
    q = segno.make(SITE, error='m')
    buf = io.BytesIO()
    q.save(buf, kind='svg', xmldecl=False, svgns=True, scale=4, border=1, dark='#1b1a17', light=None)
    return buf.getvalue().decode('utf-8')

def page(lang, c, qr):
    exp = ''.join(f"<li><div class='top'><h3>{esc(n)}</h3><span class='when'>{esc(w)}</span></div><p class='what'>{esc(f)}</p><p>{esc(d)}</p></li>" for n, f, w, d in c['exp'])
    edu = ''.join(f"<li><h3>{esc(a)}</h3><p>{esc(b)} <span class='muted'>· {esc(w)}</span></p></li>" for a, b, w in c['edu'])
    avail = ''.join(f"<li><span>{esc(k)}</span><span>{esc(v)}</span></li>" for k, v in c['avail'])
    skills = ''.join(f"<li>{esc(s)}</li>" for s in c['skills'])
    langs = ''.join(f"<li><span>{esc(a)}</span><span class='muted'>{esc(b)}</span></li>" for a, b in c['langs'])
    certs = ''.join(f"<li>{esc(s)}</li>" for s in c['certs'])
    stripe = '<span></span>' * 26
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{esc(c['title'])}</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="stripe">{stripe}</div>
<header class="head">
  <div class="who"><h1>Juul Sanders</h1><p>{esc(c['role'])} · {esc(c['place'])}</p></div>
  <div class="contact"><p><a href="mailto:juulsanders@hotmail.com">juulsanders@hotmail.com</a></p><p>{esc(c['site_label'])}: <a href="{SITE}">juulsanders-alt.github.io/portfolio-juul</a></p></div>
</header>
<div class="cols">
  <div class="main">
    <section><h2>{esc(c['profile_h'])}</h2><p>{esc(c['profile'])}</p></section>
    <section><h2>{esc(c['exp_h'])}</h2><ul class="exp">{exp}</ul></section>
    <section><h2>{esc(c['edu_h'])}</h2><ul class="edu">{edu}</ul></section>
  </div>
  <aside>
    <div class="avail"><h2>{esc(c['avail_h'])}</h2><ul class="kv">{avail}</ul></div>
    <div class="side">
      <section><h2>{esc(c['skills_h'])}</h2><ul>{skills}</ul></section>
      <section><h2>{esc(c['lang_h'])}</h2><ul class="kv">{langs}</ul></section>
      <section><h2>{esc(c['cert_h'])}</h2><ul>{certs}</ul></section>
      <section><h2>{esc(c['other_h'])}</h2><p>{esc(c['other'])}</p></section>
    </div>
    <div class="qr">{qr}<p>{esc(c['qr'])}</p></div>
  </aside>
</div>
</body></html>"""

def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(QR_DIR, exist_ok=True)
    q = segno.make(SITE, error='m')
    q.save(os.path.join(QR_DIR, 'qr-portfolio.png'), scale=14, border=2, dark='#1b1a17')
    q.save(os.path.join(QR_DIR, 'qr-portfolio.svg'), scale=10, border=2, dark='#1b1a17')
    qr = qr_svg()
    # De HTML wordt in build/out gezet en via een lokale server (poort 8765, zie README) geprint met playwright-cli.
    # Start eerst:  python -m http.server 8765 --bind 127.0.0.1 --directory <deze map>
    out_html = os.path.join(ROOT, 'build', 'out')
    os.makedirs(out_html, exist_ok=True)
    # Het printen naar PDF gebeurt daarna met build/print.sh (playwright-cli).
    for lang, c in C.items():
        with open(os.path.join(out_html, f'cv-{lang}.html'), 'w', encoding='utf-8') as f:
            f.write(page(lang, c, qr))
        print('html klaar:', os.path.join(out_html, f'cv-{lang}.html'))

if __name__ == '__main__':
    main()
