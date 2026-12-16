#!/usr/bin/env python3
"""Prisrobot: kontrollerer de håndaflæste abonnementer mod selskabernes egne sider.

Robotten opfinder aldrig noget. Den gør kun én ting: for hvert abonnement i
data/manuelle_priser.json ser den, om datamængde og pris stadig står sammen på
selskabets egen prisside. Gør de det, forlænges aflæsningsdato og udløb.
Gør de det ikke, røres reglen ikke, og afvigelsen skrives i
data/prisrobot_log.json, så et menneske kan læse siden.

Den præsenterer sig ærligt og respekterer robots.txt.
"""
import json, os, re, sys, time
from datetime import date, timedelta
from urllib import robotparser
from urllib.parse import urlparse

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGLER = os.path.join(ROD, "data", "manuelle_priser.json")
LOG = os.path.join(ROD, "data", "prisrobot_log.json")
UA = ("Mozilla/5.0 (compatible; TelemobilPrisrobot/1.0; "
      "+https://telemobil.dk/metode/)")
FORLAENG_DAGE = 14
# Selvrettelse er slået fra: en uafhængig gennemgang viste, at robotten kunne
# skrive en ny intropris ind som fast normalpris. Indtil hvert selskab har sin
# egen præcise læser, melder robotten kun afvigelser, og et menneske retter.
SELVRET = False
VINDUE = 320          # tegn mellem datamængde og pris på selskabets side

# Sider pr. selskab, hvor alle selskabets abonnementer står med pris.
SIDER = {
    "greentel": ["https://www.greentel.dk/mobilabonnement/",
                 "https://www.greentel.dk/mobilabonnement/billige-abonnementer/",
                 "https://www.greentel.dk/mobilabonnement/fri-tale/"],
    "flexii": ["https://www.flexii.dk/mobilabonnement"],
    "call-me": ["https://www.callme.dk/abonnementer/mobil/"],
    "unotel": ["https://www.unotel.dk/mobilabonnementer"],
    "telenor": ["https://www.telenor.dk/shop/abonnementer/abonnementer-til-dig/"],
    "3": ["https://www.3.dk/shop/abonnementer/fri-tale-20-gb/"],
    "oister": ["https://www.oister.dk/mobilabonnement/"],
    "altibox": ["https://www.altibox.dk/mobilabonnementer"],
    "nettalk": ["https://www.nettalk.dk/"],
    "telmore": ["https://www.telmore.dk/mobilabonnement"],
    "yousee": ["https://yousee.dk/shop/mobilabonnement"],
    "eesy": ["https://eesy.dk/"],
}


def flad(tekst):
    return re.sub(r"\s+", " ", tekst.replace(" ", " "))


def data_moenster(gb):
    if gb is None:
        return None
    if gb >= 9999:
        return r"(?:fri|ubegrænset|ubegr\.)\s*(?:GB\s*)?data|data\s*:?\s*fri"
    if 0 < gb < 1:
        return rf"(?<![\d.,]){int(round(gb * 1000))}\s*MB"
    tal = str(int(gb))
    if len(tal) > 3:                               # 1000 GB skrives også 1.000 GB
        tal = tal[:-3] + r"\.?" + tal[-3:]
    return rf"(?<![\d.,]){tal}\s*GB"


def pris_moenster(pris):
    return rf"(?<![\d.,]){int(pris)}(?:,00)?\s*(?:,-|kr\b|KR\b|/md\b)"


EU_FOER = re.compile(r"(EU|heraf|udland\w*|roaming|ekstra|\+)[ :]{0,2}$", re.I)
EU_EFTER = re.compile(r"^\W{0,3}(i\s+)?(EU\b|i\s+udland|uden\s+for|ekstra|delt|roaming|heraf|i\s+\d+\s+lande)", re.I)


def data_steder(tekst, gb):
    """Steder, hvor datamængden står som abonnementets egen datamængde.
    "20 GB i EU", "heraf 20 GB" og "20 GB ekstra data" tæller ikke."""
    dm = data_moenster(gb)
    if dm is None:
        return
    for d in re.finditer(dm, tekst, re.I):
        if EU_FOER.search(tekst[max(0, d.start() - 14): d.start()]):
            continue
        if EU_EFTER.search(tekst[d.end(): d.end() + 22]):
            continue
        yield d


def staar_sammen(tekst, gb, pris, intro=None, intro_mdr=None):
    """Står prisen som en af de første priser lige efter datamængden?

    En pris et andet sted i nærheden (nabokortet, en tilkøbspakke, en telefon)
    tæller ikke. Har abonnementet introtilbud, skal intropris, normalpris og
    antallet af måneder alle stå i samme kort."""
    for d in data_steder(tekst, gb):
        med_sted = priser_med_sted(tekst, d.end())[: 2 if intro else 1]
        foerste = [p for p, _ in med_sted]
        if pris not in foerste:
            continue
        if not intro:
            return True
        if intro not in foerste:
            continue
        kort = tekst[max(0, d.start() - 60): med_sted[-1][1] + 40]
        if intro_mdr and not re.search(rf"(?<!\d){int(intro_mdr)}\s*(mdr|md\b|måned)", kort, re.I):
            continue
        return True
    return False


ALLE_PRISER = re.compile(r"(?<![\d.,])(\d{2,3})(?:,00)?\s*(?:,-|kr\b|KR\b|/md\b)")
IKKE_PRIS = re.compile(r"(mindstepris|min\.?\s?pris|(?<!gratis )oprettelse|spar|gebyr|rabat|fragt|alene)\W{0,4}(i\s+\d+\s+mdr\.?\W{0,3})?$", re.I)


def priser_med_sted(tekst, slut):
    """(pris, slutposition) for priserne i kortet efter en datamængde, i rækkefølge."""
    ud = []
    for m in ALLE_PRISER.finditer(tekst, slut, slut + VINDUE):
        if not IKKE_PRIS.search(tekst[max(0, m.start() - 40): m.start()]):
            ud.append((int(m.group(1)), m.end()))
    return ud


def priser_efter(tekst, slut):
    return [p for p, _ in priser_med_sted(tekst, slut)]


def plads(tekst, gb, pris):
    """På hvilke pladser (1., 2. ... pris efter datamængden) står prisen?"""
    pladser = set()
    for d in data_steder(tekst, gb):
        p = priser_efter(tekst, d.end())
        if pris in p:
            pladser.add(p.index(pris))
    return pladser


def ny_pris(tekst, gb, gammel, plads_nr):
    """Prisen på den plads, hvor selskabets andre kort har deres pris.
    Kun ét entydigt bud godtages, og det må højst afvige 40 % fra den gamle."""
    bud = set()
    for d in data_steder(tekst, gb):
        p = priser_efter(tekst, d.end())
        if len(p) > plads_nr:
            bud.add(p[plads_nr])
    if len(bud) == 1:
        b = bud.pop()
        if b != gammel and abs(b - gammel) <= 0.4 * gammel:
            return b
    return None


def regel_tal(r):
    """Datamængde og de priser, reglen påstår står på selskabets side."""
    s, m, ny = r.get("saet", {}), r.get("match", {}), r.get("ny") or {}
    gb = s.get("data_gb", ny.get("data_gb", m.get("data_gb")))
    pris = s.get("pris", ny.get("pris", m.get("pris")))
    intro = s.get("intro_pris", ny.get("intro_pris"))
    return gb, pris, intro


def regel_intro_mdr(r):
    s, ny = r.get("saet", {}), r.get("ny") or {}
    return s.get("intro_mdr", ny.get("intro_mdr"))


def kontroller(regler, tekster):
    """Returnerer (bekræftede indeks, afvigelser). Rører ikke reglerne."""
    ok, afvig = [], []
    for i, r in enumerate(regler):
        u = r.get("udbyder")
        if u not in tekster or r.get("fjern") or r.get("robot") is False:
            continue
        gb, pris, intro = regel_tal(r)
        if gb is None or pris is None:
            continue
        # Regler, der kun retter vilkår (5G, EU-data), kan robotten ikke efterprøve.
        if not r.get("ny") and not ({"pris", "intro_pris"} & set(r.get("saet", {}))):
            continue
        t = tekster[u]
        if u == "norlys":
            t = t.get(str((r.get("ny") or {}).get("id", "").rsplit("-", 1)[-1]), "")
        elif isinstance(t, dict):
            # Flexiis "Bestem selv" har fire prislister: Danmark/EU og 4G/5G.
            if r.get("url") == FLEXII_BESTEM:
                m = r.get("match", {})
                t = t.get(("eu" if m.get("eu_gb") else "dk") + ("5" if m.get("femg") else "4"), "")
            else:
                t = t["faste"]
        mdr = regel_intro_mdr(r) if intro else None
        if r.get("ny") and not intro:
            # Introtilbuddet kan stå i en søsterregel, der rammer dette abonnement.
            m0 = r.get("match", {})
            for x in regler:
                sx = x.get("saet", {})
                if (x is not r and x.get("udbyder") == u and not x.get("ny") and sx.get("intro_pris")
                        and all(m0.get(k, (r.get("ny") or {}).get(k)) == v for k, v in x.get("match", {}).items())):
                    intro, mdr = sx["intro_pris"], sx.get("intro_mdr")
        fundet = staar_sammen(t, gb, pris, intro, mdr)
        navn = (r.get("ny") or {}).get("navn") or f"{u} {gb} GB {pris} kr."
        if fundet:
            ok.append(i)
        else:
            d = re.search(data_moenster(gb), t, re.I)
            afvig.append({"regel": i, "tekst": t, "udbyder": u, "abonnement": navn, "data_gb": gb,
                          "pris": pris, "intro_pris": intro,
                          "udsnit": (t[max(0, d.start() - 150): d.end() + 250] if d
                                     else "Datamængden står slet ikke på siden"),
                          "besked": "Datamængde og pris står ikke længere sammen på selskabets side"})
    return ok, afvig


FLEXII_BESTEM = "https://www.flexii.dk/bestemselvmobilabonnement"


def flexii_bestem_selv(ctx):
    """Klikker Flexiis prisvælger igennem og gemmer hvert trin pr. prisliste."""
    page = ctx.new_page()
    ud = {}
    try:
        svar = page.goto(FLEXII_BESTEM, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(6000)
        if not svar or svar.status != 200:
            raise RuntimeError("HTTP-fejl")
        # Cookiebanneret dækker vælgeren. Vælg kun de nødvendige.
        try:
            page.get_by_text(re.compile("kun nødvendige", re.I)).first.click(timeout=4000)
            page.wait_for_timeout(800)
        except Exception:
            pass

        # Samme klik, som en besøgende laver: vælg område og net, gå helt ned
        # i datamængde og derefter ét trin op ad gangen.
        ud = page.evaluate("""async () => {
          const B = t => [...document.querySelectorAll('button')].find(
            b => b.offsetParent && b.innerText.replace(/\\s+/g, ' ').trim().startsWith(t));
          const sov = ms => new Promise(r => setTimeout(r, ms));
          const snit = () => {
            const t = document.body.innerText.replace(/\\s+/g, ' ');
            const i = t.indexOf('Vælg færre GB');
            return i < 0 ? '' : t.slice(Math.max(0, i - 40), i + 150);
          };
          const ud = {};
          for (const [k, a, b] of [['dk4', 'Få kun data i Danmark', 'Vælg 4G netværk'],
                                   ['dk5', 'Få kun data i Danmark', 'Vælg 5G netværk'],
                                   ['eu4', 'Få data i hele EU', 'Vælg 4G netværk'],
                                   ['eu5', 'Få data i hele EU', 'Vælg 5G netværk']]) {
            if (!B(a) || !B(b)) return {fejl: 'knapperne blev ikke fundet'};
            B(a).click(); await sov(500); B(b).click(); await sov(500);
            for (let i = 0; i < 14; i++) {
              const f = B('Vælg færre GB'); if (!f || f.disabled) break;
              f.click(); await sov(300);
            }
            const trin = [];
            for (let i = 0; i < 14; i++) {
              const s = snit(); if (!s || s === trin[trin.length - 1]) break;
              trin.push(s);
              const f = B('Vælg flere GB'); if (!f || f.disabled) break;
              f.click(); await sov(400);
            }
            ud[k] = trin.join(' ¦ ');
          }
          return ud;
        }""")
        if ud.get("fejl") or not all(ud.get(k) for k in ("dk4", "dk5", "eu4", "eu5")):
            raise RuntimeError("prisvælgeren kunne ikke læses: " + json.dumps(ud, ensure_ascii=False)[:400])
    finally:
        page.close()
    return ud


NORLYS_VAELGER = "https://shop.norlys.dk/mobil/abonnementer/fri-data/bestil-abonnement/"


def norlys_vaelger(ctx):
    """Vælger hver hastighed hos Norlys og gemmer oversigten "Din løsning" for hver."""
    page = ctx.new_page()
    ud = {}
    try:
        svar = page.goto(NORLYS_VAELGER, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(6000)
        if not svar or svar.status != 200:
            raise RuntimeError("HTTP-fejl")
        try:
            page.get_by_text(re.compile("afvis alle", re.I)).first.click(timeout=4000)
            page.wait_for_timeout(800)
        except Exception:
            pass
        for mbit in (10, 100, 1000):
            page.get_by_text(f"Op til {mbit} Mbit", exact=True).first.click(timeout=8000, force=True)
            stykke = ""
            for _ in range(10):                    # prisen hentes efter klikket
                page.wait_for_timeout(1500)
                t = flad(page.evaluate("document.body.innerText"))
                i = t.find("Din løsning")
                stykke = t[i: i + 260] if i >= 0 else ""
                if stykke and "Indlæser" not in stykke:
                    break
            if "Indlæser" in stykke:
                raise RuntimeError("prisen blev ikke færdigindlæst")
            # Oversigten skal selv sige, hvilken hastighed den gælder.
            if f"Op til {mbit} Mbit" not in stykke:
                raise RuntimeError(f"oversigten viste ikke {mbit} Mbit: {stykke[:160]}")
            ud[str(mbit)] = stykke
    finally:
        page.close()
    return ud


def hent_tekster(regler):
    from playwright.sync_api import sync_playwright
    tekster, fejl = {}, []
    egne = {}
    for r in regler:
        if r.get("url") and r.get("udbyder") in SIDER and r["url"] != FLEXII_BESTEM:
            egne.setdefault(r["udbyder"], [])
            if r["url"] not in SIDER[r["udbyder"]] and r["url"] not in egne[r["udbyder"]]:
                egne[r["udbyder"]].append(r["url"])
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(user_agent=UA, locale="da-DK",
                                  viewport={"width": 1280, "height": 2000})
        for slug, urls in SIDER.items():
            urls = urls + egne.get(slug, [])
            dele = []
            for url in urls:
                p = urlparse(url)
                rp = robotparser.RobotFileParser()
                rp.set_url(f"{p.scheme}://{p.netloc}/robots.txt")
                try:
                    rp.read()
                    if not rp.can_fetch("TelemobilPrisrobot", url):
                        fejl.append({"udbyder": slug, "url": url, "besked": "robots.txt siger nej"})
                        dele = None
                        break
                except Exception:
                    pass
                page = ctx.new_page()
                try:
                    svar = page.goto(url, wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(6000)
                    if not svar or svar.status != 200:
                        raise RuntimeError(f"HTTP {svar.status if svar else '?'}")
                    dele.append(page.evaluate("document.body ? document.body.innerText : ''"))
                except Exception as f:
                    fejl.append({"udbyder": slug, "url": url,
                                 "besked": str(f).splitlines()[0][:160]})
                    dele = None
                finally:
                    page.close()
                if dele is None:
                    break
                time.sleep(2)
            # Kun når ALLE selskabets sider er læst, kontrolleres selskabet.
            if dele:
                tekster[slug] = flad(" ¦ ".join(dele))
        try:
            tekster["norlys"] = norlys_vaelger(ctx)
        except Exception as f:
            fejl.append({"udbyder": "norlys", "url": NORLYS_VAELGER,
                         "besked": str(f).splitlines()[0][:300]})
        if "flexii" in tekster:
            try:
                priser = flexii_bestem_selv(ctx)
                priser["faste"] = tekster["flexii"]
                tekster["flexii"] = priser
            except Exception as f:
                fejl.append({"udbyder": "flexii", "url": FLEXII_BESTEM,
                             "besked": str(f).splitlines()[0][:600]})
                tekster["flexii"] = {"faste": tekster["flexii"]}
        browser.close()
    return tekster, fejl


def main():
    with open(REGLER, encoding="utf-8") as f:
        d = json.load(f)
    regler = d["rettelser"]
    tekster, fejl = hent_tekster(regler)
    ok, afvig = kontroller(regler, tekster)

    i_dag = date.today()
    nyt_udloeb = (i_dag + timedelta(days=FORLAENG_DAGE)).isoformat()
    pr_udbyder = {}
    for a in afvig:
        pr_udbyder.setdefault(a["udbyder"], [0, 0])[1] += 1
    for i in ok:
        pr_udbyder.setdefault(regler[i]["udbyder"], [0, 0])[1] += 1
    for i in ok:
        pr_udbyder[regler[i]["udbyder"]][0] += 1

    aendret = 0
    for i in ok:
        if regler[i].pop("robot_afvig", None):
            regler[i].pop("robot_afvig_dato", None)
            aendret += 1
    for i in ok:
        r = regler[i]
        u = r["udbyder"]
        # Sikring: falder under halvdelen af et selskabs abonnementer igennem,
        # er siden nok lavet om. Så forlænges intet hos det selskab.
        n_ok, n_alle = pr_udbyder[u]
        if n_ok * 2 < n_alle:
            continue
        # Udløbne regler vækkes ikke til live af robotten; dem læser et menneske.
        if r.get("udloeber") and i_dag.isoformat() <= r["udloeber"] < nyt_udloeb:
            r["udloeber"] = nyt_udloeb
            r["aflaest"] = i_dag.isoformat()
            r["aflaest_af"] = "robot"
            aendret += 1

    # Står pris og data ikke længere sammen hos selskabet, må abonnementet højst
    # blive stående i tre dage mere. Så når et menneske at læse siden, og en
    # forkert pris bliver ikke hængende. Gælder kun, når resten af selskabets
    # side blev genkendt; ellers er det siden, der er lavet om.
    kort_frist = (i_dag + timedelta(days=3)).isoformat()
    # Selvrettelse af en ændret pris. Sker kun, når alt dette holder:
    #  - abonnementet har ikke introtilbud, og selskabet har kun ét med den datamængde
    #  - mindst tre af selskabets andre abonnementer blev bekræftet i dag, og
    #    deres pris står alle på samme plads i kortet
    #  - abonnementets egen pris stod på netop den plads, sidst den blev bekræftet
    #  - på den plads står der ét entydigt tal, højst 40 % fra den gamle pris
    # Husk, hvor i kortet hver bekræftet pris står. Det er forudsætningen for,
    # at robotten senere tør rette netop det abonnement.
    for i in ok:
        r = regler[i]
        tx = tekster[r["udbyder"]]
        if isinstance(tx, dict):
            continue
        g2, p2, _ = regel_tal(r)
        pl = plads(tx, g2, p2)
        ny_pl = min(pl) if pl else None
        if r.get("robot_plads") != ny_pl:
            r["robot_plads"] = ny_pl
            aendret += 1

    rettet = []
    for a in (list(afvig) if SELVRET else []):
        r = regler[a["regel"]]
        u, gb, t = a["udbyder"], a["data_gb"], a.pop("tekst")
        if a["intro_pris"] or r.get("robot_ret") is False:
            continue
        samme_gb = [x for x in regler if x.get("udbyder") == u and not x.get("fjern")
                    and regel_tal(x)[0] == gb and x.get("url") == r.get("url")]
        if len(samme_gb) != 1:
            continue
        faelles = None
        n = 0
        for i in ok:
            x = regler[i]
            if x.get("udbyder") != u or x.get("url") != r.get("url"):
                continue
            g2, p2, _ = regel_tal(x)
            tx = tekster[u]
            if isinstance(tx, dict):
                continue
            pl = plads(tx, g2, p2)
            faelles = pl if faelles is None else faelles & pl
            n += 1
        if n < 3 or not faelles or isinstance(t, dict):
            continue
        if r.get("robot_plads") != min(faelles):
            continue
        b = ny_pris(t, gb, a["pris"], min(faelles))
        if b is None:
            continue
        maal = r["saet"] if ("pris" in r.get("saet", {}) or not r.get("ny")) else r["match"]
        maal["pris"] = b
        r["aflaest"] = i_dag.isoformat()
        r["aflaest_af"] = "robot"
        r["udloeber"] = max(r.get("udloeber", ""), nyt_udloeb)
        rettet.append({"udbyder": u, "abonnement": a["abonnement"], "data_gb": gb,
                       "gammel_pris": a["pris"], "ny_pris": b})
        afvig.remove(a)
        aendret += 1

    for a in afvig:
        a.pop("tekst", None)
        r = regler[a.pop("regel")]
        n_ok, n_alle = pr_udbyder[a["udbyder"]]
        prisregel = bool(r.get("ny")) or "pris" in r.get("saet", {}) or "intro_pris" in r.get("saet", {})
        # Én afvigende kørsel kan være en fejllæsning. Fristen sættes først, når
        # afvigelsen har stået to kørsler i træk.
        # To kørsler samme dag tæller som én.
        if r.get("robot_afvig_dato") != i_dag.isoformat():
            r["robot_afvig"] = r.get("robot_afvig", 0) + 1
            r["robot_afvig_dato"] = i_dag.isoformat()
            aendret += 1
        a["kørsler_i_træk"] = r["robot_afvig"]
        if (prisregel and r["robot_afvig"] >= 2 and n_ok >= 2 and n_ok * 2 >= n_alle
                and r.get("udloeber", "") > kort_frist):
            r["udloeber"] = kort_frist
            a["forkortet_til"] = kort_frist
            aendret += 1

    log = {"koert": i_dag.isoformat(),
           "selskaber_laest": sorted(tekster),
           "bekraeftet": {u: f"{a} af {b}" for u, (a, b) in sorted(pr_udbyder.items())},
           "forlaenget": aendret,
           "rettet_af_robotten": rettet,
           "afvigelser": afvig,
           "kunne_ikke_laeses": fejl}
    with open(LOG, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=1)
    if aendret:
        with open(REGLER + ".ny", "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        os.replace(REGLER + ".ny", REGLER)
    print(json.dumps({k: log[k] for k in ("bekraeftet", "forlaenget")}, ensure_ascii=False))
    print(f"{len(afvig)} afvigelser, {len(fejl)} sider kunne ikke læses")


if __name__ == "__main__":
    sys.exit(main())
