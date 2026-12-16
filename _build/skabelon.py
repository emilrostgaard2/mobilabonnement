import html as _html
import re
# -*- coding: utf-8 -*-
"""Skabelonlag for telemobil.dk — HTML-shell, navigation og genbrugelige komponenter."""

import json
import html

DOMAENE = "https://telemobil.dk"
SITENAVN = "Telemobil"

# Sættes af build.py fra data/site.json. Står tomt, viser footeren ingenting
# frem for en tom linje.
FIRMA = {"navn": None, "cvr": None, "cvr_url": None}

# Skrevet i første person. En navngiven person, der siger "jeg", vejer mere end
# en redaktion, der siger "vi" — både for læseren og i Googles vurdering af,
# hvem der står bag indholdet.
FORFATTER = {
    "navn": "Emil Rostgaard",
    "rolle": "Stifter og redaktør, Telemobil",
    "linkedin": "https://www.linkedin.com/in/emil-rostgaard-702809195/",
    "billede": "/assets/img/emil-rostgaard.webp",
    "bio": ("Jeg har arbejdet med digitale sammenligningstjenester og "
            "forbrugerøkonomi siden 2018 og står bag flere danske prisportaler. "
            "Jeg læser selv udbydernes abonnementsvilkår igennem, og jeg har "
            "skrevet den metode, alle tal på Telemobil bygger på, både for "
            "mobilabonnementer og internet."),
}

# Menuen viser kun de sider, folk faktisk leder efter. Resten står i footeren.
# En liste på 22 punkter kan ikke skimmes — den bliver til en mur, man lukker igen.
SAMMENLIGN_MENU = [
    ("/billigste-mobilabonnement/", "Billigste mobilabonnement", "Alle abonnementer sorteret efter pris"),
    ("/bedste-mobilabonnement/", "Bedste mobilabonnement", "Bedst samlet værdi"),
    ("/kampagner/", "Kampagner og tilbud", "Intropriser og gaver lige nu"),
    ("/mobilabonnement-med-fri-data/", "Fri data", "Ubegrænset data i Danmark"),
    ("/mobilabonnement-med-fri-tale/", "Fri tale", "Ubegrænsede opkald og sms"),
    ("/mobilabonnement-uden-binding/", "Uden binding", "Opsig når du vil"),
    ("/mobilabonnement-med-streaming/", "Med streaming", "Streamingtjenester i prisen"),
    ("/mobilabonnement-med-lydbog/", "Med lydbog", "Podcast og lydbøger inkluderet"),
    ("/mobilabonnement-med-musik/", "Med musik", "Musik, podcast og lydbøger"),
    ("/mobilabonnement-med-esim/", "Med eSIM", "Klar samme dag"),
    ("/mobilabonnement-med-5g/", "Med 5G", "Hurtigst hvor der er dækning"),
    ("/mobilabonnement-til-boern/", "Til børn", "Trygt og uden overraskelser"),
    ("/mobilabonnement-under-100-kr/", "Under 100 kr.", "Alle billige abonnementer"),
]

# Alt det øvrige — findes i footeren og i krydslinks, ikke i topmenuen.
SAMMENLIGN_OEVRIGE = [
    ("/prisudvikling/", "Prisudvikling", "Stiger eller falder priserne?"),
    ("/mobilabonnement-med-telefon/", "Med telefon", "Regn efter før du binder dig"),
    ("/mobilabonnement-uden-data/", "Uden data", "Kun tale og sms"),
    ("/mobilabonnement-til-unge/", "Til unge", "Meget data, ingen binding"),
    ("/mobilabonnement-til-aeldre/", "Til ældre", "Tryghed frem for laveste pris"),
    ("/taletidskort/", "Taletidskort", "Forudbetalt uden regning"),
    ("/mobilabonnement-1-10-gb/", "1–10 GB", "Til let brug"),
    ("/mobilabonnement-10-30-gb/", "11–30 GB", "Danmarks mest almindelige"),
    ("/mobilabonnement-30-50-gb/", "31–49 GB", "Til pendleren"),
    ("/mobilabonnement-50-gb/", "50–99 GB", "Til storforbrugeren"),
    ("/mobilabonnement-100-gb/", "100 GB og op", "Mobilen som internet"),
]

# Flad liste — sitemap og krydslinks vil have dem alle.
SAMMENLIGN = SAMMENLIGN_MENU + SAMMENLIGN_OEVRIGE

VAERKTOEJER = [
    ("/daekningskort/", "Dækningstjek", "Se hvilket net der dækker hos dig"),
    ("/sammenlign/", "Udbyder mod udbyder", "To selskaber side om side"),
    ("/driftsstatus/", "Driftsstatus", "Er der nedbrud på nettet?"),
    ("/hvem-ringer-til-mig/", "Hvem ringer til mig?", "Slå et ukendt nummer op"),
    ("/speedtest/", "Hastighedstest", "Mål din forbindelse"),
    ("/12-maaneders-prisen/", "12-måneders-prisen", "Sådan regner vi"),
    ("/prisberegner/", "Prisberegner", "Hvad koster dit tilbud reelt?"),
]

VAERKTOEJER_OEVRIGE = [
    ("/mobilabonnement-med-streaming/tjenester/", "Streaming pr. tjeneste", "Netflix, HBO Max, Disney+ …"),
    ("/netvaerk/", "Mobilnetværk", "TDC NET, Telenor/Norlys og 3"),
    ("/landekoder/", "Landekoder", "Alle telefonkoder med søgning"),
    ("/hvad-koster-et-mobilabonnement/", "Hvad koster det?", "Gennemsnit og statistik"),
    ("/ordbog/", "Teleordbog", "Alle begreber forklaret"),
    ("/pin-og-puk-kode/", "PIN- og PUK-kode", "Simkortet er spærret?"),
]

MENU = [
    ("/billigste-mobilabonnement/", "Billigste mobilabonnement"),
    ("/bedste-mobilabonnement/", "Bedste mobilabonnement"),
    ("/guides/", "Guides"),
    ("/om-os/", "Om Telemobil"),
]


# Bredbåndssektionen har sine egne undersider. Sættes af build.py.
BREDBAAND_MENU = [
    ("/bredbaand/", "Billigste bredbånd"),
    ("/bredbaand/fibernet/", "Billigste fibernet"),
    ("/bredbaand/5g/", "Billigste 5G-internet"),
    ("/bredbaand/kabel-internet/", "Kabel-internet"),
    ("/internet-priser/", "Internet priser"),
    ("/bredbaand/udbydere/", "Internetudbydere"),
    ("/bredbaand/adressetjek/", "Tjek din adresse"),
    ("/speedtest/", "Hastighedstest"),
    ("/bredbaand/guides/", "Guides til internet"),
]

# Sættes af build.py til scoremaerkat(). Uden den vises intet — skabelonen
# kender ikke til scoren, og beregningen bliver hvor dataene er.
SCOREMAERKAT = None
SCORETAL = None

NAV_UDBYDERE = []
HURTIGPRIS = ""
OPDATERET_GLOBAL = ""
# {abonnements-id: [(dato "ÅÅÅÅ-MM-DD", normalpris), ...]} — sættes af build.py
PRISHIST = {}
_MD_KORT = ["jan.", "feb.", "mar.", "apr.", "maj", "juni", "juli", "aug.", "sep.", "okt.", "nov.", "dec."]


INTERNET_STIER = set()


def er_internetside(sti):
    """Sider i internetsektionen: her peger knappen i menuen på bredbånd, ikke mobil."""
    return (sti.startswith(("/bredbaand/", "/internet-priser/")) or sti == "/speedtest/"
            or sti in INTERNET_STIER)


TOPSTRIBE = ""
TOPSTRIBE_SIDER = set()


def _kort_dato(iso):
    try:
        aa, mm, dd = iso.split("-")
        return f"{int(dd)}. {_MD_KORT[int(mm) - 1]}"
    except (ValueError, IndexError, AttributeError):
        return ""


def _kildetekst(a, u):
    m = a.get("manuel")
    if m and (a.get("uden_provision") or m.get("ny")):
        return f"Pris aflæst på {e(m['kilde'])} {e(_kort_dato(m['aflaest']))}"
    if m and m.get("vilkaar"):
        return (f"Pris fra {e(_gen(u['navn']))} datafeed, hentet {e(OPDATERET_GLOBAL)}. "
                f"Vilkår aflæst på {e(m['kilde'])} {e(_kort_dato(m['aflaest']))}")
    if m:
        return (f"Pris aflæst på {e(m['kilde'])} {e(_kort_dato(m['aflaest']))}, "
                f"fordi {e(_gen(u['navn']))} datafeed viste en ældre pris")
    return f"Pris fra {e(_gen(u['navn']))} datafeed, hentet {e(OPDATERET_GLOBAL)}"


def hist_linje(aid, pris_nu):
    """Lille prisgraf og én linje om normalprisen siden første måling.
    Vises først, når der er mindst en uges målinger, og kun ud fra egne målinger."""
    s = PRISHIST.get(aid) or []
    if len(s) < 7:
        return ""
    priser = [p for _, p in s]
    lo, hi = min(priser), max(priser)
    aa, mm, dd = s[0][0].split("-")
    siden = f"{int(dd)}. {_MD_KORT[int(mm) - 1]}"
    if lo == hi:
        tekst = f"Normalpris uændret siden {siden}"
    elif pris_nu <= lo:
        tekst = f"Laveste normalpris siden {siden} (højest: {kr(hi)} kr.)"
    else:
        tekst = f"Laveste normalpris siden {siden}: {kr(lo)} kr."
    w, h, n = 56, 16, len(priser)
    sp = (hi - lo) or 1
    pkt = " ".join(f"{round(i * w / (n - 1), 1)},{round(h - 2 - (p - lo) / sp * (h - 4), 1) if hi != lo else h / 2}"
                   for i, p in enumerate(priser))
    return (f'<div class="pk-hist" title="Normalpris målt {n} dage siden {siden}">'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true" focusable="false">'
            f'<polyline points="{pkt}" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linejoin="round" stroke-linecap="round"/></svg><span>{tekst}</span></div>')

# Uden en versionsnøgle ville browsere holde fast i den gamle CSS og JS i et år,
# fordi .htaccess sætter Cache-Control: immutable. Nøglen skifter, når filen gør.
# Skrifterne ligger på min egen server. Google Fonts sendte hver besøgendes
# IP-adresse til Google (GDPR) og kostede to ekstra forbindelser.
SKRIFTER = "@font-face{font-family:'Bricolage Grotesque';font-style:normal;font-weight:200 800;font-display:swap;src:url(/assets/fonts/bricolage-grotesque.woff2) format('woff2-variations'),url(/assets/fonts/bricolage-grotesque.woff2) format('woff2')}@font-face{font-family:'Inter';font-style:normal;font-weight:100 900;font-display:swap;src:url(/assets/fonts/inter-variabel.woff2) format('woff2-variations'),url(/assets/fonts/inter-variabel.woff2) format('woff2')}"

def _filversion(relativ_sti):
    import hashlib
    import os as _os
    rod = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
    f = _os.path.join(rod, relativ_sti.lstrip("/"))
    try:
        with open(f, "rb") as fh:
            return hashlib.sha1(fh.read()).hexdigest()[:8]
    except OSError:
        return "0"


CSS_INLINE = ""
CSS_V = _filversion("assets/css/telemobil.css")
KRITISK = {}          # sidetype -> kritisk CSS (udfyldes af build)
KRITISK_VAELGER = None  # funktion sti -> sidetype (sættes af build)


def kritisk_css(sti):
    """Den CSS, der lægges direkte i siden. Kun det, sidetypen bruger; resten
    hentes asynkront som en cachet fil. Findes der ingen beregnet kritisk CSS
    for typen, bruges hele stylesheetet som før."""
    typ = KRITISK_VAELGER(sti) if KRITISK_VAELGER else None
    return KRITISK.get(typ) or CSS_INLINE
JS_V = _filversion("assets/js/telemobil.js")


def e(t):
    """Escaper tekst til HTML."""
    return html.escape(str(t), quote=True)


def kr(v):
    """Formaterer et kronebeløb dansk."""
    return f"{v:,.0f}".replace(",", ".")


def gb_tekst(gb):
    if gb >= 9999:
        return "Fri data"
    if 0 < gb < 1:
        return f"{round(gb * 1000)} MB"
    return f"{gb} GB" if gb > 0 else "Ingen data"


def gns12(a):
    """Reel gennemsnitspris pr. md. over 12 mdr. inkl. intropris og oprettelse."""
    if a.get("forbrugsafregnet"):
        return None
    m = min(a.get("intro_mdr") or 0, 12)
    ip = a.get("intro_pris")
    # Nogle selskaber sælger pakker, der gælder 30 dage ad gangen. Et år er 365 dage,
    # så der skal købes 365/30 pakker og ikke 12.
    perioder = 365 / a["periode_dage"] if a.get("periode_dage") else 12
    total = (ip * m if (ip is not None and m) else 0) + a["pris"] * (perioder - m)
    return (total + a.get("oprettelse", 0)) / 12


def netlabel(u):
    """Kort netværksetiket til tabeller. MVNO = udbyder uden eget net."""
    n = u.get("netvaerk", "")
    if n in ("", "MVNO", "Se udbyder"):
        return "MVNO"
    if n == "3":
        return "Nettet fra 3"
    if n == "TN-Network":
        return "TN-Network"
    return f"{e(n)}-nettet" if n == "TDC NET" else f"{e(n)}s net"


# ---------------------------------------------------------------- HTML-shell

MAANEDER_ISO = {"januar": "01", "februar": "02", "marts": "03", "april": "04", "maj": "05",
                "juni": "06", "juli": "07", "august": "08", "september": "09",
                "oktober": "10", "november": "11", "december": "12"}


def opdateret_til_iso(tekst):
    """Konverterer '13. august 2026' til ISO-format til meta-tags."""
    m = re.match(r"(\d{1,2})\. (\w+) (\d{4})", tekst or "")
    if not m:
        return ""
    dag, maaned, aar = m.groups()
    return f"{aar}-{MAANEDER_ISO.get(maaned, '01')}-{int(dag):02d}"


def indholdsfortegnelse(html, minimum=4):
    """Bygger ToC af H2'er og giver dem id, så de kan linkes til."""
    # Alle H2'er i indholdet — også dem, der allerede har et id, og dem med
    # markup indeni. Tidligere kom kun nøgne <h2>…</h2> med, så fire-fem
    # overskrifter pr. side manglede i indholdsfortegnelsen.
    def slug(t):
        s = t.lower()
        for a, b in (("æ", "ae"), ("ø", "oe"), ("å", "aa"), ("é", "e")):
            s = s.replace(a, b)
        s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
        if len(s) > 60:
            s = s[:60].rsplit("-", 1)[0]
        return s

    rene, brugte, ids = [], {}, set()

    def tag(m):
        attrs, indre = m.group(1) or "", m.group(2)
        t = _html.unescape(re.sub(r"<[^>]+>", "", indre)).strip()
        t = re.sub(r"\s+", " ", t)
        if not t or 'class="fb-titel"' in attrs or "sr-only" in attrs:
            return m.group(0)
        mid = re.search(r'id="([^"]+)"', attrs)
        if mid:
            s = mid.group(1)
        else:
            s = slug(t)
            base, n = s, 2
            while s in ids:
                s, n = f"{base}-{n}", n + 1
            attrs = f' id="{s}"' + attrs
        ids.add(s)
        if t not in brugte:
            rene.append(t)
            brugte[t] = s
        return f"<h2{attrs}>{indre}</h2>"

    ny = re.sub(r"<h2((?:\s[^>]*)?)>(.*?)</h2>", tag, html, flags=re.S)
    if len(rene) < minimum:
        return html, ""
    html = ny

    punkter = "".join(f'<li><a href="#{brugte[t]}">{e(t)}</a></li>' for t in rene)
    toc = f'''<nav class="toc" aria-label="Indhold">
  <div class="toc-titel">Indhold på siden</div>
  <ol>{punkter}</ol>
</nav>'''
    return html, toc


def laesetid(html):
    tekst = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", html, flags=re.S))
    return max(1, round(len(tekst.split()) / 200))


# Logobåndet siger "jeg sammenligner priser fra". Det giver mening på sider med
# en prissammenligning. På en guide, et værktøj eller en side om os selv er det
# bare støj mellem overskriften og indholdet.
UDEN_LOGOBAAND = (
    "/guides/", "/om-os/", "/om/", "/metode/", "/saadan-tjener-vi-penge/",
    "/udbydere/", "/daekningskort/", "/hvem-ringer-til-mig/", "/speedtest/",
    "/12-maaneders-prisen/", "/kontakt/", "/presse/", "/ordbog/", "/landekoder/",
    "/cookiepolitik/", "/privatlivspolitik/", "/prisudvikling/", "/netvaerk/",
    "/bredbaand/", "/kampagner/", "/pin-og-puk-kode/",
)


def _logoer_i_hero(hero, efter_hero):
    """På sider, hvor hero'en ellers står tom til højre, flyttes logo-gitteret
    op i hero'en. Så er der ikke et tomt felt, og selskaberne er det første,
    man ser. Forsiden og sider med billede beholder deres egen højre side."""
    if not (efter_hero and 'class="logogitter"' in efter_hero and hero
            and "hl-gitter" not in hero and '<div class="">' in hero):
        return hero, efter_hero
    start = efter_hero.index('<div class="lg-indre">') + len('<div class="lg-indre">')
    slut = efter_hero.rindex("</div>\n</div>")
    indre = efter_hero[start:slut]
    hero = hero.replace('<div class="">', '<div class="hl-gitter hl-gitter-logoer">', 1)
    tom = "      </div>\n      \n    </div>\n  </div>\n</section>"
    if tom not in hero:
        return hero, efter_hero
    hero = hero.replace(tom, f'      </div>\n      <div class="hero-selskaber">{indre}</div>\n    </div>\n  </div>\n</section>')
    return hero, ""


def kort_beskrivelse(t, maks=158):
    """Meta description over ~160 tegn bliver klippet af Google midt i en sætning.
    Jeg klipper selv ved sidste hele sætning, der kan være der."""
    t = " ".join(t.split())
    if len(t) <= maks:
        return t
    cut = t[:maks]
    # Et punktum efter et tal ("11. november") eller en forkortelse ("pr. GB")
    # er ikke et sætningsslut.
    bedst = -1
    for m in re.finditer(r"[.!?] ", cut):
        i = m.start()
        foer = cut[:i].rsplit(" ", 1)[-1].lower()
        if cut[i] == "." and (foer[-1:].isdigit() or foer in (
                "pr", "ca", "kr", "md", "mdr", "fx", "inkl", "ekskl", "nov", "dec", "jan", "feb",
                "mar", "apr", "jun", "jul", "aug", "sep", "okt", "bl.a", "f.eks", "nr", "maks", "min")):
            continue
        bedst = i
    if bedst >= 80:
        return cut[:bedst + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:—–- ") + "…"


def shell(*, sti, titel, beskrivelse, indhold, jsonld=None, krumme=None,
          hero=None, efter_hero="", opdateret="", ekstra_hoved="", toc=True,
          og_billede=None):
    if efter_hero and "logobaand" in efter_hero and sti.startswith(UDEN_LOGOBAAND):
        efter_hero = ""
    indhold, _toc = indholdsfortegnelse(indhold)
    toc = _toc if toc else ""
    if toc:
        indhold = indhold.replace('<section class="sektion baand-smal artikel">',
                                  f'<section class="sektion baand-smal">{toc}</section>'
                                  '<section class="sektion baand-smal artikel">', 1)
    beskrivelse = kort_beskrivelse(beskrivelse)
    opdateret_iso = opdateret_til_iso(opdateret)
    """Bygger en komplet HTML-side."""
    kanonisk = DOMAENE + sti
    blokke = ""
    hero, efter_hero = _logoer_i_hero(hero, efter_hero)
    for blok in (jsonld or []):
        blokke += ('<script type="application/ld+json">'
                   + json.dumps(blok, ensure_ascii=False, separators=(",", ":"))
                   + "</script>\n")

    def aktiv(href):
        return ' aria-current="page"' if sti == href else ""

    sammenlign_punkter = "".join(
        f'<a href="{h}"{aktiv(h)}><span class="mp-navn">{e(t)}</span></a>'
        for h, t, _b in SAMMENLIGN_MENU
    )

    vaerktoej_punkter = "".join(
        f'<a href="{h}"{aktiv(h)}><span class="mp-navn">{e(t)}</span></a>'
        for h, t, _b in VAERKTOEJER
    )
    bredbaand_punkter = "".join(
        f'<a href="{h}"{aktiv(h)}><span class="mp-navn">{e(t)}</span></a>'
        for h, t in BREDBAAND_MENU
    )
    udbyder_punkter = "".join(
        f'<a href="/udbydere/{u["slug"]}/"{aktiv("/udbydere/" + u["slug"] + "/")}>'
        # Tom alt er korrekt: navnet står i teksten ved siden af, og en
        # skærmlæser skal ikke læse det to gange.
        f'<img src="/assets/img/logoer/{u["logo"]}" alt="" aria-hidden="true" loading="lazy"'
        f' width="{round(u.get("logo_w", 240) * 18 / u.get("logo_h", 96))}" height="18" decoding="async">'
        f'<span>{e(u["navn"])}</span></a>'
        for u in NAV_UDBYDERE
    )

    navpunkter = f'''
<div class="nav-gruppe">
  <button type="button" class="nav-knap" aria-expanded="false" aria-controls="menu-sammenlign">
    Sammenlign <span class="pil-ned" aria-hidden="true"></span>
  </button>
  <div class="nav-menu nav-menu-enkel" id="menu-sammenlign">{sammenlign_punkter}</div>
</div>
<div class="nav-gruppe">
  <button type="button" class="nav-knap" aria-expanded="false" aria-controls="menu-bredbaand">
    Bredbånd <span class="pil-ned" aria-hidden="true"></span>
  </button>
  <div class="nav-menu nav-menu-enkel" id="menu-bredbaand">{bredbaand_punkter}</div>
</div>
<div class="nav-gruppe">
  <button type="button" class="nav-knap" aria-expanded="false" aria-controls="menu-udbydere">
    Udbydere <span class="pil-ned" aria-hidden="true"></span>
  </button>
  <div class="nav-menu nav-menu-logoer" id="menu-udbydere">
    {udbyder_punkter}
    <a href="/udbydere/" class="nav-alle">Alle mobilselskaber og anmeldelser</a>
    {'<a href="/bredbaand/udbydere/" class="nav-alle">Internetudbydere</a>' if BREDBAAND_MENU else ''}
  </div>
</div>'''
    for href, tekst in MENU:
        if href in ("/billigste-mobilabonnement/", "/bedste-mobilabonnement/"):
            continue
        a = ' aria-current="page"' if sti == href or (href != "/" and sti.startswith(href)) else ""
        navpunkter += f'<a href="{href}"{a}>{e(tekst)}</a>'
    if er_internetside(sti):
        navpunkter += '<a href="/bredbaand/" class="nav-cta">Se internetpriser</a>'
    else:
        navpunkter += '<a href="/billigste-mobilabonnement/" class="nav-cta" data-hurtigpris>Se priser</a>'

    krummehtml = ""
    if krumme:
        led = ""
        for i, (href, tekst) in enumerate(krumme):
            if href and i < len(krumme) - 1:
                led += f'<li><a href="{href}">{e(tekst)}</a></li>'
            else:
                led += f'<li>{e(tekst)}</li>'
        if len(krumme) > 1:  # forsiden har ingen sti at vise
            krummehtml = f'<nav class="krumme baand" aria-label="Brødkrumme"><ol>{led}</ol></nav>'

    return f"""<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(beskrivelse)}">
<link rel="canonical" href="{kanonisk}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta name="author" content="{e(FORFATTER['navn'])}">
<meta property="og:image:width" content="{og_billede[1] if og_billede else 1200}">
<meta property="og:image:height" content="{og_billede[2] if og_billede else 630}">
<meta name="geo.region" content="DK">
<meta name="language" content="Danish">
<meta name="publisher" content="Telemobil">
<meta property="article:modified_time" content="{opdateret_iso or OPDATERET_ISO_GLOBAL}">
<meta name="rating" content="general">
<meta name="geo.placename" content="Aarhus, Danmark">
<meta property="og:type" content="{"article" if sti == "/internet-priser/" or (sti.startswith("/guides/") and sti.count("/") > 2 and "/side-" not in sti) else "website"}">
<meta property="og:locale" content="da_DK">
<meta property="og:site_name" content="{SITENAVN}">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(beskrivelse)}">
<meta property="og:url" content="{kanonisk}">
<meta property="og:image" content="{DOMAENE}{og_billede[0] if og_billede else '/assets/img/telemobil-social.png'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titel)}">
<meta name="twitter:description" content="{e(beskrivelse)}">
<meta name="twitter:image" content="{DOMAENE}{og_billede[0] if og_billede else '/assets/img/telemobil-social.png'}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0B1026">
<script>document.documentElement.className+=" js";</script>
<link rel="preload" href="/assets/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-variabel.woff2" as="font" type="font/woff2" crossorigin>
<style>{SKRIFTER}{kritisk_css(sti)}</style>
<link rel="preload" href="/assets/css/telemobil.min.css?v={CSS_V}" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="/assets/css/telemobil.min.css?v={CSS_V}"></noscript>
{ekstra_hoved}
</head>
<body>
<a class="spring" href="#indhold">Spring til indhold</a>
{TOPSTRIBE if sti in TOPSTRIBE_SIDER else ""}
<header class="hoved">
  <div class="baand">
    <a href="/" class="logo" aria-label="Telemobil forside">
      <span class="logo-maerke" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
      <span class="logo-tekst">Tele<em>mobil</em></span>
    </a>
    <button class="burger" aria-label="Åbn menu" aria-expanded="false" aria-controls="hovedmenu">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="hovedmenu" aria-label="Hovedmenu">{navpunkter}</nav>
  </div>
</header>

{hero or ''}
{efter_hero}
{krummehtml}

<main id="indhold">
{indhold}
</main>

{fod(opdateret)}
{"" if er_internetside(sti) else HURTIGPRIS}
{blokke}<script src="/assets/js/telemobil.js?v={JS_V}" defer></script>
</body>
</html>
"""


# Ankertekster i footeren med det, folk søger på
FOD_BB_NAVNE = {"/bredbaand/fibernet/": "Billigste fibernet",
                "/bredbaand/5g/": "Billigste 5G-internet",
                "/bredbaand/kabel-internet/": "Billigste kabel-internet"}


def bredbaandsfod():
    """Bredbåndskolonnen i footeren.

    Bygges af BREDBAAND_MENU, så den forsvinder helt, hvis feedet fejler og
    siderne ikke bliver bygget. Ellers står der døde links på 120 sider."""
    punkter = [(h, t) for h, t in BREDBAAND_MENU if h != "/bredbaand/"]
    if not BREDBAAND_MENU:
        return ""
    return f"""      <div>
        <div class="fodtitel">Internet og bredbånd</div>
        <ul>
          <li><a href="/bredbaand/">Billigste bredbånd</a></li>
          {"".join(f'<li><a href="{h}">{e(FOD_BB_NAVNE.get(h, t))}</a></li>' for h, t in punkter)}
        </ul>
      </div>"""


def cvrlinje():
    """CVR i footeren, med link til det officielle register.

    Et registreret selskab bag sitet er et af de få tillidssignaler, en læser
    selv kan efterprøve. Jeg linker til Virk frem for en aggregator, fordi det
    er kilden."""
    if not FIRMA.get("cvr"):
        return ""
    navn = e(FIRMA.get("navn") or "")
    if FIRMA.get("cvr_url"):
        nr = (f'<a href="{e(FIRMA["cvr_url"])}" rel="noopener nofollow" target="_blank">'
              f'CVR {e(FIRMA["cvr"])}</a>')
    else:
        nr = f'CVR {e(FIRMA["cvr"])}'
    return f'<br>{navn} · {nr}' if navn else f'<br>{nr}'


def fod(opdateret):
    """Kompakt footer. Kategorierne ligger i menuen — her er kun det nødvendige."""
    return f"""<footer class="fod">
  <div class="baand">
    <div class="fod-gitter">
      <div class="fod-om">
        <a href="/" class="logo">
          <span class="logo-maerke" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
          <span class="logo-tekst">Tele<em>mobil</em></span>
        </a>
        <p>Dansk sammenligning af mobilabonnementer og internet. Jeg beregner
        <a href="/12-maaneders-prisen/">12-måneders-prisen</a> — den reelle pris, når
        intropris, normalpris og oprettelse regnes sammen.</p>
        <p class="fod-adresse">
          Telemobil<br>
          Lundbyesgade 13<br>
          8000 Aarhus C<br>
          <a href="mailto:kontakt@telemobil.dk">kontakt@telemobil.dk</a>
          {cvrlinje()}
        </p>
      </div>

      <div>
        <div class="fodtitel">Flere sammenligninger</div>
        <ul>
          <li><a href="/">Sammenlign mobilabonnementer</a></li>
          <li><a href="/udbydere/">Alle udbydere</a></li>
          <li><a href="/mobilabonnement-med-telefon/">Med telefon</a></li>
          <li><a href="/mobilabonnement-uden-data/">Uden data</a></li>
          <li><a href="/mobilabonnement-til-unge/">Til unge</a></li>
          <li><a href="/mobilabonnement-til-aeldre/">Til ældre</a></li>
          <li><a href="/taletidskort/">Taletidskort</a></li>
          <li><a href="/prisudvikling/">Prisudvikling</a></li>
          <li><a href="/prisarkiv/">Prisarkiv</a></li>
        </ul>
      </div>

      {bredbaandsfod()}

      <div>
        <div class="fodtitel">Efter datamængde</div>
        <ul>
          <li><a href="/mobilabonnement-1-10-gb/">1–10 GB</a></li>
          <li><a href="/mobilabonnement-10-30-gb/">10–30 GB</a></li>
          <li><a href="/mobilabonnement-30-50-gb/">30–50 GB</a></li>
          <li><a href="/mobilabonnement-50-gb/">50 GB og op</a></li>
          <li><a href="/mobilabonnement-100-gb/">100 GB og op</a></li>
          <li><a href="/hvad-koster-et-mobilabonnement/">Hvad koster det?</a></li>
        </ul>
      </div>

      <div>
        <div class="fodtitel">Værktøjer og guides</div>
        <ul>
          <li><a href="/guides/">Alle guides</a></li>
          <li><a href="/daekningskort/">Dækningstjek</a></li>
          <li><a href="/speedtest/">Hastighedstest</a></li>
          <li><a href="/prisberegner/">Prisberegner</a></li>
          <li><a href="/driftsstatus/">Driftsstatus</a></li>
          <li><a href="/kampagner/">Kampagner</a></li>
          <li><a href="/netvaerk/">Mobilnetværk</a></li>
          <li><a href="/hvem-ringer-til-mig/">Hvem ringer til mig?</a></li>
          <li><a href="/landekoder/">Landekoder</a></li>
          <li><a href="/pin-og-puk-kode/">PIN- og PUK-kode</a></li>
          <li><a href="/mobilabonnement-med-streaming/tjenester/">Streaming pr. tjeneste</a></li>
          <li><a href="/ordbog/">Teleordbog</a></li>
          <li><a href="/aabne-data/">Åbne prisdata</a></li>
        </ul>
      </div>

      <div>
        <div class="fodtitel">Om Telemobil</div>
        <ul>
          <li><a href="/om-os/">Om Telemobil og mig</a></li>
          <li><a href="/om/emil-rostgaard/">{e(FORFATTER['navn'])}</a></li>
          <li><a href="/metode/">Min metode</a></li>
          <li><a href="/telemobil-score/">Telemobil-scoren</a></li>
          <li><a href="/anmeldelser/">Anmeldelser af selskaber</a></li>
          <li><a href="/saadan-tjener-vi-penge/">Sådan tjener Telemobil penge</a></li>
          <li><a href="/kontakt/">Kontakt</a></li>
          <li><a href="/presse/">Presse</a></li>
          <li><a href="/mobilpriser/">Mobilpriser i tal</a></li>
          <li><a href="/rettelser/">Rettelser</a></li>
          <li><a href="https://www.linkedin.com/company/telemobil-dk/" rel="me noopener" target="_blank">Telemobil på LinkedIn</a></li>
        </ul>
      </div>
    </div>

    <div class="fod-bund">
      <span>© {opdateret[-4:] or '2026'} Telemobil · Priser er vejledende og kan ændre sig.</span>
      <span class="fod-jura">
        <a href="/privatlivspolitik/">Privatliv</a>
        <a href="/cookiepolitik/">Cookies</a>
        <button type="button" class="fod-knap" data-cookievalg>Cookieindstillinger</button>
        <a href="/saadan-tjener-vi-penge/">Annonceoplysning</a>
      </span>
    </div>
    <p class="fod-provision">Telemobil modtager provision fra udvalgte udbydere, når du
    bestiller via mine links. Det påvirker ikke sorteringen i mine tabeller, som altid
    er efter pris.</p>
  </div>
</footer>"""


# ---------------------------------------------------------------- Komponenter

def afsloering(kort=False):
    if kort:
        return ('<p class="afsloering"><strong>Sådan tjener Telemobil penge:</strong> Telemobil '
                'modtager provision fra de fleste selskaber, når du bestiller via mine links. Det påvirker ikke '
                'rækkefølgen i tabellerne, som sorteres efter den metode, der står over tabellen — aldrig efter provision. '
                '<a href="/saadan-tjener-vi-penge/">Læs mere</a>.</p>')
    return ('<p class="afsloering"><strong>Annoncørinformation:</strong> Telemobil er gratis at '
            'bruge. Jeg modtager provision fra udvalgte udbydere, når du klikker videre og '
            'bestiller. Det koster dig ikke ekstra, og det ændrer ikke sorteringen i mine '
            'tabeller, som aldrig sker efter provision. Udbydere kan ikke betale sig til en bedre '
            'placering eller en bedre omtale. <a href="/saadan-tjener-vi-penge/">Se hele '
            'forretningsmodellen</a>.</p>')


def forfatterboks(gennemgået=None):
    """Forfatterboksen. Navngiven person, førstepersonsbio og et efterprøveligt
    selskab bag — det er de tre ting, en læser kan kontrollere."""
    f = FORFATTER
    cvr = ""
    if FIRMA.get("cvr"):
        navn = e(FIRMA.get("navn") or "")
        url = FIRMA.get("cvr_url")
        nr = (f'<a href="{e(url)}" rel="noopener nofollow" target="_blank">'
              f'CVR {e(FIRMA["cvr"])}</a>' if url else f'CVR {e(FIRMA["cvr"])}')
        cvr = (f'<p class="fb-selskab">Telemobil drives af <strong>{navn}</strong>, '
               f'{nr}. Du kan slå selskabet op i Det Centrale '
               f'Virksomhedsregister.</p>')
    return f"""<aside class="forfatter">
  <img src="{f['billede']}" width="88" height="88"
       alt="{e(f['navn'])}, stifter af Telemobil" loading="lazy">
  <div>
    <h3>{e(f['navn'])}</h3>
    <div class="rolle">{e(f['rolle'])}</div>
    <p>{e(f['bio'])}</p>
    {cvr}
    <div class="links">
      <a href="/om/emil-rostgaard/">Om mig</a>
      <a href="{f['linkedin']}" rel="me noopener nofollow" target="_blank">LinkedIn</a>
      <a href="/telemobil-score/">Telemobil-scoren</a>
      <a href="/metode/">{"Sådan tester jeg" if HAR_TESTS else "Sådan vurderer jeg"}</a>
    </div>
  </div>
</aside>"""


OPDATERET_ISO_GLOBAL = ""  # sættes af build.py
HAR_TESTS = False  # sættes af build.py, når data/tests.json har rigtige tests


def _gen(navn):
    if navn[-1:].isdigit():
        return navn + "'s"
    return navn + ("'" if navn[-1:].lower() in "sxz" else "s")


def _afsloering(abonnementer):
    """Oplysningen over en liste skal passe til netop de links, listen har."""
    uden = [a for a in abonnementer if a.get("uden_provision")]
    link = '<a href="/saadan-tjener-vi-penge/">Sådan tjener Telemobil penge</a>'
    if abonnementer and len(uden) == len(abonnementer):
        return ('<p class="liste-afsloering"><strong>Ingen reklamelinks her:</strong> Jeg får ikke provision '
                f'for abonnementerne i denne liste. Knapperne går direkte til selskabets egen side. {link}</p>')
    if uden:
        return ('<p class="liste-afsloering"><strong>Annonce:</strong> De fleste knapper er reklamelinks. Jeg får provision, '
                'når du bestiller via dem. Selskaber, jeg ikke får provision fra, er mærket på kortet. Det koster '
                f'ikke ekstra og påvirker aldrig rækkefølgen. {link}</p>')
    return ('<p class="liste-afsloering"><strong>Annonce:</strong> Knapperne er reklamelinks. Jeg får provision, '
            f'når du bestiller via dem. Det koster ikke ekstra og påvirker aldrig rækkefølgen. {link}</p>')


def gennemgangslinje(opdateret, fakta="Priser fra selskabernes produktfeeds via Adtraction og fra selskabernes egne sider"):
    """Forfatternavnet linker til profilsiden. Et navn uden link kan ikke
    efterprøves — og så er det ikke et tillidssignal, bare en påstand."""
    return f"""<div class="gennemgang">
  <span>Skrevet af <a href="/om/emil-rostgaard/" rel="author"><b>{e(FORFATTER['navn'])}</b></a></span>
  <span>Opdateret <b>{e(opdateret)}</b></span>
  <span>{e(fakta)}</span>
</div>"""


def faqblok(sporgsmaal, overskrift="Ofte stillede spørgsmål"):
    dele = "".join(
        f"<details><summary>{e(s['sp'])}</summary><p>{e(s['sv'])}</p></details>"
        for s in sporgsmaal
    )
    return f"""<section class="sektion baand-smal">
  <h2>{e(overskrift)}</h2>
  <div class="faq">{dele}</div>
</section>"""


def laesvidere(links, overskrift="Læs videre"):
    punkter = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in links)
    return f"""<aside class="laesvidere">
  <h3>{e(overskrift)}</h3>
  <ul>{punkter}</ul>
</aside>"""


def ctabaand(titel, tekst, knaptekst="Sammenlign alle abonnementer", href="/billigste-mobilabonnement/"):
    return f"""<section class="sektion baand">
  <div class="ctabaand afslør">
    <h2>{e(titel)}</h2>
    <p>{e(tekst)}</p>
    <a href="{href}" class="knap knap-puls">{e(knaptekst)}</a>
  </div>
</section>"""


# ---------------------------------------------------------------- Tabel

def beregn_maerker(abonnementer):
    """Udpeger hvad hvert abonnement er bedst til — relativt til de viste."""
    m = {}
    def saet(a, tekst, klasse):
        if a:
            m.setdefault(a["id"], [])
            if len(m[a["id"]]) < 2:
                m[a["id"]].append((tekst, klasse))

    betalte = [a for a in abonnementer if a["pris"] > 0 and not a.get("forbrugsafregnet")]
    med_data = [a for a in betalte if a["data_gb"] > 0]
    endelig = [a for a in med_data if a["data_gb"] < 9999]
    frie = [a for a in betalte if a["data_gb"] >= 9999]

    if betalte:
        saet(min(betalte, key=lambda a: a["pris"]), "Laveste normalpris", "puls")
    if endelig:
        saet(min(endelig, key=lambda a: a["pris"] / a["data_gb"]), "Bedste pris pr. GB", "puls")
        saet(max(endelig, key=lambda a: a["data_gb"]), "Mest data", "signal")
    if frie:
        _uden_loft = [a for a in frie if not a.get("loft_mbit")]
        if _uden_loft:
            saet(min(_uden_loft, key=lambda a: a["pris"]), "Billigste fri data", "signal")
    if med_data:
        saet(max(med_data, key=lambda a: a.get("eu_gb", 0)), "Flest EU-data", "berry")
        saet(min(med_data, key=lambda a: gns12(a) or 9e9), "Lavest over 12 mdr.", "puls")
    intro = [a for a in betalte if a.get("intro_pris") is not None and a.get("intro_mdr")]
    if intro:
        saet(max(intro, key=lambda a: a["intro_mdr"]), "Længst introperiode", "sol")
    stream = [a for a in betalte if a.get("streaming")]
    if stream:
        saet(max(stream, key=lambda a: len(a["streaming"])), "Flest tjenester", "sol")
    return m


def _netgruppe(u):
    """Rå netværksnøgle til filtrering."""
    n = (u.get("netvaerk") or "").strip()
    if n in ("", "MVNO", "Se udbyder"):
        return "MVNO"
    return n


def stjerner(u, *, kompakt=False):
    """Anmeldelsesscore som fem stjerner, hvor den delvise stjerne fyldes med CSS.

    Jeg bruger ikke halvstjerne-tegn — de findes ikke i alle skrifttyper og
    falder tilbage til noget tilfældigt. I stedet lægges fem fyldte stjerner
    oven på fem tomme og klippes til den rigtige bredde.

    Trustpilot må gerne nævnes ved navn som kilde. Det, man ikke må, er at
    bruge deres logo eller grønne stjerne — derfor mine egne."""
    tp = (u.get("trustpilot") or {})
    score, antal, hentet = tp.get("score"), tp.get("antal"), tp.get("hentet")
    if not score:
        return ""
    try:
        from datetime import date as _d
        _h = _d.fromisoformat(hentet)
        hentet = f"{_h.day}. {('januar februar marts april maj juni juli august september oktober november december').split()[_h.month - 1]} {_h.year}"
    except (TypeError, ValueError):
        pass
    pct = max(0, min(100, round(score / 5 * 100)))
    tal = f"{score:.1f}".replace(".", ",")
    graf = (f'<span class="tp-stjerner" role="img" aria-label="{tal} af 5 stjerner">'
            f'<span class="tp-tom" aria-hidden="true"></span>'
            f'<span class="tp-fyld" aria-hidden="true" style="width:{pct}%"></span></span>')
    if kompakt:
        titel = (f"Trustpilot {tal} af 5"
                 + (f" · {kr(antal)} anmeldelser" if antal else "")
                 + (f" · hentet {hentet}" if hentet else ""))
        return (f'<span class="tp tp-lille" title="{e(titel)}">{graf}'
                f'<span class="tp-under"><b>{tal}</b> <i>på Trustpilot</i></span></span>')
    an = f" baseret på {kr(antal)} anmeldelser" if antal else ""
    da = f" Hentet {e(hentet)}." if hentet else ""
    return (f'<p class="tp tp-stor">{graf}'
            f'<span><strong>{tal} af 5</strong> på Trustpilot{an}.{da}</span></p>')


def _kortnavn(a, u):
    """'Oister – Oister 12 GB' → '12 GB · Fri tale'. Selskabet står i logoet."""
    n = " ".join(a["navn"].split())
    for praefiks in (u["navn"], u["navn"].split()[0]):
        if n.lower().startswith(praefiks.lower() + " ") or n.lower() == praefiks.lower():
            n = n[len(praefiks):].strip(" –-·")
            break
    if not n:
        n = gb_tekst(a["data_gb"])
    if "tale" in n.lower():
        return n
    return f"{n} med fri tale" if a["tale"] == "fri" else f'{n}, {a["tale"]} tale'


def prisrække(a, u, billigst_pr_gb=False, gnsnit_aar=None, dyn=None,
              score=""):
    """Ét abonnement som kompakt rækkekort med foldbare detaljer."""
    logo = f"/assets/img/logoer/{u['logo']}"
    forbrug = a.get("forbrugsafregnet")
    intro = a.get("intro_pris") is not None and a.get("intro_mdr")
    vist_pris = a["intro_pris"] if intro else a["pris"]

    pr_gb = a["pris"] / a["data_gb"] if 0 < a["data_gb"] < 9999 else 0
    pr_gb_tekst = (f"{pr_gb:.2f}".replace(".", ",") + " kr.") if pr_gb else "—"
    g = gns12(a)
    aar = (g * 12) if g is not None else 0

    # Pakker, der gælder 30 dage, købes 365/30 = 12,17 gange på et år.
    _per = 365 / a["periode_dage"] if a.get("periode_dage") else 12
    _pt = lambda v: (f"{v:.2f}".replace(".", ",") if a.get("periode_dage") else f"{v:g}")
    if intro:
        m = min(a["intro_mdr"], 12)
        formel = (f'{a["intro_pris"]}×12' if m >= 12
                  else f'{a["intro_pris"]}×{m} + {a["pris"]}×{_pt(_per - m)}')
    else:
        formel = f'{a["pris"]}×{_pt(_per)}'
    if a.get("oprettelse"):
        formel += f' + {a["oprettelse"]}'
    formel = f"({formel}) ÷ 12"

    # ---- Faneblad over kortet: ét budskab, ikke fem -----------------------
    dyn_liste = (dyn or {}).get(a["id"], [])
    if a.get("badge"):
        flagtekst, flagklasse = e(a["badge"]), "sol"
    elif intro:
        _hvor = "den første måned" if a["intro_mdr"] == 1 else "de første %s mdr." % a["intro_mdr"]
        flagtekst = f'{kr(a["intro_pris"])} kr./md. {_hvor}'
        flagklasse = "nat"
    elif dyn_liste:
        flagtekst, flagklasse = e(dyn_liste[0][0]), dyn_liste[0][1]
    else:
        flagtekst, flagklasse = "", ""
    flag = (f'<span class="pk-flag pk-flag-{flagklasse}">{flagtekst}</span>'
            if flagtekst else "")

    # ---- Fire nøgletal — det folk faktisk scanner efter ------------------
    _eu = ("—" if a["data_gb"] == 0 else "Fri" if a.get("eu_gb", 0) >= 9999
           else "Ingen" if not a.get("eu_gb") else f'{a["eu_gb"]} GB')
    stats = [
        (gb_tekst(a["data_gb"]), "data i DK"),
        ("Fri" if a["tale"] == "fri" else e(a["tale"]), "tale"),
        (_eu, "EU-data"),
        ("Ingen" if a["binding"] == 0 else f'{a["binding"]} mdr.', "binding"),
    ]
    statbokse = "".join(f'<div class="pk-stat"><b>{v}</b><span>{t}</span></div>'
                        for v, t in stats)

    # ---- Højst tre plusser, så rækken ikke svulmer op -------------------
    plus = []
    if a["binding"] == 0:
        plus.append("Ingen binding")
    if not a.get("oprettelse"):
        plus.append("Ingen oprettelse")
    if a.get("femg") and a["data_gb"] > 0:
        plus.append("5G")
    if a.get("esim"):
        plus.append("eSIM")
    if a.get("streaming"):
        n = len(a["streaming"])
        plus.append(f'{n} streamingtjeneste{"r" if n > 1 else ""}')
    if a.get("eu_gb", 0) >= 9999:
        plus.append("Fri EU-data")
    chips = "".join(f'<span class="pk-chip">{e(t)}</span>' for t in plus[:3])

    # ---- Advarsler hører i detaljepanelet, ikke i rækken ----------------
    advarsler = []
    if a["data_gb"] > 0 and not a.get("eu_gb"):
        advarsler.append("Ingen EU-data inkluderet — data i udlandet koster ekstra.")
    if a.get("sms") and a["sms"] != "fri":
        advarsler.append("Sms er begrænset." if a["sms"].lower().startswith("begr")
                         else f'Sms er begrænset til {e(a["sms"])}.')
    if a.get("oprettelse"):
        advarsler.append(f'Oprettelse på {kr(a["oprettelse"])} kr. betales én gang.')
    advarhtml = ("<ul class=\"pk-advar\">"
                 + "".join(f"<li>{t}</li>" for t in advarsler) + "</ul>") if advarsler else ""

    eu_tekst = ("—" if a["data_gb"] == 0 else "Fri" if a.get("eu_gb", 0) >= 9999
                else "Ingen" if not a.get("eu_gb") else f'{a["eu_gb"]} GB')
    fakta = [
        ("Netværk", netlabel(u)),
        ("EU-data", eu_tekst),
        ("Pris pr. GB", pr_gb_tekst),
        ("Sms", "Fri" if a.get("sms") == "fri" else e(a.get("sms") or "—")),
        ("Samlet på 12 mdr.", f'{kr(aar)} kr.' if aar else "—"),
        ("Gns. pr. md. over 12 mdr.", f'{kr(g)} kr.' if g is not None else "—"),
    ]
    if a.get("streaming"):
        fakta.append(("Streaming", e(", ".join(a["streaming"]))))
    faktahtml = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in fakta)

    # ---- Prisblok --------------------------------------------------------
    if forbrug:
        prisblok = ('<div class="pk-tal"><b>0</b><span>kr.</span></div>'
                    '<div class="pk-under">+ takst pr. minut og sms</div>')
    elif intro:
        prisblok = (f'<div class="pk-tal"><b>{kr(a["intro_pris"])}</b><span>kr.</span></div>'
                    f'<div class="pk-under">Herefter {kr(a["pris"])} kr./md.</div>')
    else:
        prisblok = (f'<div class="pk-tal"><b>{kr(a["pris"])}</b><span>kr.</span></div>'
                    f'<div class="pk-under">Fast pris</div>')
    if not forbrug and aar:
        prisblok += f'<div class="pk-under">{kr(aar)} kr. det første år</div>'
    if a.get("uden_provision"):
        prisblok += f'<div class="pk-manuel">Jeg får ikke provision fra {e(u["navn"])} på mobil</div>'
    if a.get("bemaerk"):
        prisblok += f'<div class="pk-manuel">{e(a["bemaerk"])}</div>'
    if a.get("periode_dage"):
        prisblok += f'<div class="pk-manuel">Prisen gælder pr. {a["periode_dage"]} dage. Snittet er regnet om til et helt år.</div>'
    if a.get("manuel"):
        prisblok += f'<div class="pk-manuel">{"Vilkår" if a["manuel"].get("vilkaar") else "Pris"} aflæst på {e(a["manuel"]["kilde"])} {e(_kort_dato(a["manuel"]["aflaest"]))}</div>'

    spar = ""
    if gnsnit_aar and not forbrug and aar and (gnsnit_aar - aar) / 12 >= 5:
        spar = f'<div class="pk-spar">{kr((gnsnit_aar - aar) / 12)} kr./md. under listens gennemsnit</div>'

    # ---- Filterflag ------------------------------------------------------
    ekstra = []
    if a.get("femg") and a["data_gb"] > 0:
        ekstra.append("5g")
    if a.get("esim"):
        ekstra.append("esim")
    if a.get("tale") == "fri":
        ekstra.append("fritale")
    if a.get("eu_gb", 0) > 0:
        ekstra.append("eudata")
    if a.get("streaming"):
        ekstra.append("streaming")

    tag = ("Taletid" if a["data_gb"] == 0
           else "5G" if a.get("femg") else "4G")
    panel_id = f'd-{e(a["id"])}'
    klasse = " fremhaev" if billigst_pr_gb else ""
    logo_w = round(u.get("logo_w", 240) * 40 / u.get("logo_h", 96))

    return f"""<article class="plan{klasse}" data-gb="{a['data_gb']}" data-pris="{vist_pris}"
  data-normalpris="{a['pris']}" data-prgb="{pr_gb:.4f}" data-aar="{aar:.0f}"
  data-binding="{a['binding']}" data-net="{e(_netgruppe(u))}" data-slug="{e(u['slug'])}"
  data-tilbud="{1 if intro else 0}" data-ekstra="{' '.join(ekstra)}"
  data-tp="{(u.get('trustpilot') or {}).get('score') or 0}"
  data-score="{SCORETAL(a) if SCORETAL else 0}"
  data-udbyder="{e(u['navn'])}">
  <div class="pk-raekke">
    <div class="pk-ident">
      <img src="{logo}" alt="{e(u['navn'])} logo" loading="lazy"
        width="{logo_w}" height="40" decoding="async">
      <span class="pk-tag">{tag}</span>
      {stjerner(u, kompakt=True)}
    </div>
    <div class="pk-midt">
      {flag}
      <h3 class="pk-navn"><span class="sr-only">{e(u['navn'])} </span>{e(_kortnavn(a, u))}</h3>
      <div class="pk-stats">{statbokse}</div>
      <div class="pk-chips">{chips}</div>
    </div>
    <div class="pk-pris">
      {prisblok}
      {spar}
      {hist_linje(a["id"], a["pris"])}
      <button type="button" class="pk-detaljer" aria-expanded="false"
        aria-controls="{panel_id}">Se detaljer</button>
      <a class="knap knap-primaer pk-cta" href="{a['link']}" rel="sponsored nofollow noopener"
        target="_blank" data-udgaaende="{e(u['slug'])}" data-abonnement="{e(a['id'])}"
        aria-label="Gå til {e(u['navn'])} og se {e(a['navn'])}">Gå til {e(u['navn'])}</a>
    </div>
  </div>
  <div class="pk-panel" id="{panel_id}" hidden>
    {score}
    <dl class="pk-fakta">{faktahtml}</dl>
    {advarhtml}
    <div class="pk-panelfod">
      <label class="pk-sml"><input type="checkbox" class="sml-boks" value="{e(a['id'])}"> Sammenlign</label>
      <small class="pk-kilde">{_kildetekst(a, u)}</small>
      <span class="pk-formel" title="Sådan er gennemsnittet beregnet">{formel}</span>
      <a href="/udbydere/{u['slug']}/">Læs min gennemgang af {e(u['navn'])}</a>
    </div>
  </div>
</article>"""


def _drop(navn, noegle, valg, ikon=""):
    """Én filterknap med foldemenu og flervalg."""
    punkter = "".join(
        f'<label><input type="checkbox" data-f="{noegle}" value="{e(v)}">'
        f'<span>{e(t)}</span></label>' for v, t in valg)
    return f"""<div class="fb-grp" data-gruppe="{noegle}">
      <button type="button" class="fb-knap" aria-expanded="false">{ikon}{e(navn)}<i class="fb-pil" aria-hidden="true"></i></button>
      <div class="fb-menu" hidden>{punkter}
        <button type="button" class="fb-ryd" data-ryd="{noegle}">Ryd</button>
      </div>
    </div>"""


def _find_orden(abonnementer):
    """Hvilken sortering listen faktisk har fra serveren — så sorteringsfeltet
    aldrig påstår "Pris: lav til høj" om en liste, der er sorteret efter noget andet."""
    b = [a for a in abonnementer if a["pris"] > 0]
    if len(b) < 2:
        return "pris"
    def stigende(f):
        v = [f(a) for a in b]
        return all(x <= y + 1e-9 for x, y in zip(v, v[1:]))
    vist = lambda a: a["intro_pris"] if (a.get("intro_pris") is not None and a.get("intro_mdr")) else a["pris"]
    if stigende(lambda a: (gns12(a) or 9e9)):
        return "aar"
    if stigende(vist):
        return "pris"
    if SCORETAL and stigende(lambda a: -SCORETAL(a)):
        return "score"
    return "std"


def filterbar(abonnementer, udbydere_map, forvalg=None, orden="pris"):
    """Kompakt filterlinje med foldemenuer — samme højde som én knap."""
    selskaber, net = {}, {}
    for a in abonnementer:
        u = udbydere_map[a["udbyder"]]
        selskaber[u["slug"]] = u["navn"]
        net[_netgruppe(u)] = netlabel(u)

    data_valg = [("lille", "Op til 15 GB"), ("mellem", "15–50 GB"),
                 ("stor", "50–100 GB"), ("xl", "Over 100 GB"), ("fri", "Fri data")]
    pris_valg = [("u50", "Under 50 kr."), ("50-99", "50–99 kr."),
                 ("100-149", "100–149 kr."), ("150-199", "150–199 kr."),
                 ("o200", "200 kr. og op")]
    bind_valg = [("0", "Ingen binding"), ("1-6", "Op til 6 mdr."), ("o6", "Over 6 mdr.")]
    ekstra_valg = [("5g", "5G"), ("esim", "eSIM"), ("fritale", "Fri tale"),
                   ("eudata", "EU-data"), ("streaming", "Streaming")]
    selskab_valg = sorted(selskaber.items(), key=lambda x: x[1].lower())
    net_valg = sorted(net.items(), key=lambda x: x[1].lower())

    fv = f' data-forvalg="{e(json.dumps(forvalg))}"' if forvalg else ""
    return f"""<div class="filterbar"{fv} role="group" aria-label="Filtrér abonnementer">
  <div class="fb-venstre">
    {_drop("Data", "data", data_valg)}
    {_drop("Pris", "pris", pris_valg)}
    {_drop("Binding", "binding", bind_valg)}
    {_drop("Selskab", "slug", selskab_valg)}
    {_drop("Netværk", "net", net_valg)}
    {_drop("Ekstra", "ekstra", ekstra_valg)}
    <div class="fb-grp fb-sortgrp">
      <label class="visuelt-skjult" for="fb-sorter">Sortér efter</label>
      <select id="fb-sorter" class="fb-sorter" data-sorter>
        {'<option value="std" selected>Sidens rækkefølge</option>' if orden == "std" else ""}
        <option value="aar"{" selected" if orden == "aar" else ""}>Billigst over 12 mdr.</option>
        <option value="pris"{" selected" if orden == "pris" else ""}>Laveste startpris</option>
        <option value="prgb">Pris pr. GB: lav til høj</option>
        <option value="gb">Mest data først</option>
        <option value="score"{" selected" if orden == "score" else ""}>Telemobil-score: høj til lav</option>
        <option value="tp">Bedst bedømt først</option>
      </select>
    </div>
    <button type="button" class="fb-toggle" data-kun-tilbud aria-pressed="false">
      <span aria-hidden="true">★</span> Tilbud</button>
    <button type="button" class="fb-nulstil" data-nulstil hidden>Nulstil</button>
  </div>
  <span class="fb-antal"><span data-antal-vist>{len(abonnementer)}</span></span>
</div>"""


UDVALG_SIDE = []


def _selskaber(n):
    return f"{n} selskab" if n == 1 else f"{n} selskaber"


def pristabel(abonnementer, udbydere_map, *, titel, undertitel, filtre=True,
              billigst_id=None, id_attr="sammenlign", vis=10, opdateret=None,
              forvalg=None, sorter="aar"):
    # Én sorteringsregel på hele sitet: snitpris det første år (intro, normalpris
    # og oprettelse). En side, der bevidst sorterer anderledes, sender sorter=None
    # og skriver selv, hvad der sorteres efter.
    if sorter == "aar":
        abonnementer = sorted(abonnementer,
                              key=lambda x: ((gns12(x) if x["pris"] > 0 else None) or 9e9))
        if "sorter" not in undertitel.lower():
            undertitel = (undertitel.rstrip() + " Sorteret efter snitpris det første år.").strip()
    UDVALG_SIDE.extend(abonnementer)  # bruges til sidens citérbare sætning
    if opdateret is None:
        opdateret = OPDATERET_GLOBAL
    betalte = [gns12(x) for x in abonnementer if x["pris"] > 0 and not x.get("forbrugsafregnet")]
    betalte = [x for x in betalte if x]
    gnsnit_aar = (sum(betalte) / len(betalte) * 12) if betalte else None

    dyn = beregn_maerker(abonnementer)
    orden = _find_orden(abonnementer)
    kort = ""
    for i, a in enumerate(abonnementer):
        u = udbydere_map[a["udbyder"]]
        r = prisrække(a, u, billigst_pr_gb=(i == 0 if sorter == "aar" else a["id"] == billigst_id),
                      gnsnit_aar=gnsnit_aar, dyn=dyn,
                      score=SCOREMAERKAT(a) if SCOREMAERKAT else "")
        r = r.replace('<article class="plan', f'<article data-i="{i}" class="plan', 1)
        if vis and i >= vis:
            r = r.replace('<article data-i', '<article hidden data-i', 1)
        kort += r

    resten = max(0, len(abonnementer) - vis) if vis else 0
    visflere = ""
    if resten:
        visflere = (f'<div class="vis-flere">'
                    f'<button type="button" class="knap knap-linje" data-vis-flere>'
                    f'Vis {min(10, resten)} {"abonnement" if min(10, resten) == 1 else "abonnementer"} mere</button>'
                    f'<small data-resterende>{resten} {"abonnement" if resten == 1 else "abonnementer"} tilbage</small></div>')

    filterhtml = filterbar(abonnementer, udbydere_map, forvalg, orden) if filtre else ""

    return f"""<section class="sektion baand{' med-rang' if titel.startswith('De 10 ') else ''}" id="{id_attr}">
  <div class="sektion-hoved afslør">
    <div class="sh-tekst">
      <span class="etiket">Sammenligning</span>
      <h2>{e(titel)}</h2>
      <p class="led">{undertitel}</p>
    </div>
    <p class="opdateret-stribe">
      <span class="op-prik" aria-hidden="true"></span>
      <span><strong>Opdateret {e(opdateret)}</strong> · {"Listen viser " if not filtre or sorter is None else ""}{len(abonnementer)} {"abonnement" if len(abonnementer) == 1 else "abonnementer"}
      fra {_selskaber(len({a.get("udbyder") for a in abonnementer}))} · <a href="/metode/#rangering">Sådan rangerer jeg</a></span>
    </p>
  </div>
  {filterhtml}
  <div class="listeramme afslør">
    {_afsloering(abonnementer)}
    <div class="planliste">{kort}</div>
    <p class="pk-tom" data-tom hidden>Ingen abonnementer matcher filtrene.
      <button type="button" class="knap knap-linje knap-lille" data-nulstil>Nulstil filtre</button></p>
    {visflere}
    <div class="listefod">
      <span>Klik <strong>Se detaljer</strong> for EU-data, pris pr. GB og den reelle
      12-måneders pris, hvor intropris, normalpris og oprettelse regnes sammen.</span>
      <span>Kilde: selskabernes produktfeeds via Adtraction og selskabernes egne sider</span>
    </div>
  </div>
  {afsloering(kort=True)}
</section>"""
