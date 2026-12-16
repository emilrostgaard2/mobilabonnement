#!/usr/bin/env python3
"""Prøvekørsel: kan workflowet læse selskabernes egne prissider?

Ændrer intet på siden. Gemmer kun den læste tekst og en statusfil i
data/robotproeve/, så jeg kan se, hvilke sider en prisrobot kan bygges til.
Robotten præsenterer sig ærligt og respekterer robots.txt. Bliver den
afvist, læses siden fortsat i hånden.
"""
import json, os, re, sys, time
from datetime import datetime, timezone
from urllib import robotparser
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UD = os.path.join(ROD, "data", "robotproeve")
UA = ("Mozilla/5.0 (compatible; TelemobilPrisrobot/1.0; "
      "+https://telemobil.dk/metode/)")

SIDER = {
    "greentel": ["https://www.greentel.dk/mobilabonnement/",
                 "https://www.greentel.dk/mobilabonnement/billige-abonnementer/",
                 "https://www.greentel.dk/mobilabonnement/fri-tale/"],
    "flexii": ["https://www.flexii.dk/mobilabonnement",
               "https://www.flexii.dk/bestemselvmobilabonnement"],
    "call-me": ["https://www.callme.dk/abonnementer/mobil/"],
    "unotel": ["https://www.unotel.dk/mobilabonnementer"],
    "telenor": ["https://www.telenor.dk/shop/abonnementer/abonnementer-til-dig/"],
    "3": ["https://www.3.dk/shop/abonnementer/fri-tale-20-gb/"],
    "cbb-mobil": ["https://www.cbb.dk/shop/mobilabonnementer"],
    "oister": ["https://www.oister.dk/mobilabonnement/"],
    "telmore": ["https://www.telmore.dk/mobilabonnement"],
    "yousee": ["https://yousee.dk/shop/mobilabonnement"],
    "eesy": ["https://eesy.dk/"],
    "lebara": ["https://www.lebara.dk/da/prepaid-packages.html"],
}


def maa_hente(url):
    p = urlparse(url)
    rp = robotparser.RobotFileParser()
    rp.set_url(f"{p.scheme}://{p.netloc}/robots.txt")
    try:
        rp.read()
        return rp.can_fetch("TelemobilPrisrobot", url)
    except Exception:
        return True


def main():
    os.makedirs(UD, exist_ok=True)
    status = {"koert": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "sider": []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(user_agent=UA, locale="da-DK",
                                  viewport={"width": 1280, "height": 2000})
        for slug, urls in SIDER.items():
            for i, url in enumerate(urls):
                r = {"udbyder": slug, "url": url}
                if not maa_hente(url):
                    r["resultat"] = "robots.txt siger nej"
                    status["sider"].append(r)
                    continue
                page = ctx.new_page()
                try:
                    svar = page.goto(url, wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(6000)
                    tekst = page.evaluate("document.body ? document.body.innerText : ''")
                    r["http"] = svar.status if svar else None
                    r["slut_url"] = page.url
                    r["tegn"] = len(tekst)
                    r["priser_fundet"] = len(re.findall(r"\b\d{2,3}\s*(?:kr|,-)", tekst))
                    r["gb_fundet"] = len(re.findall(r"\b\d+\s*GB\b", tekst))
                    r["resultat"] = ("læst" if r["http"] == 200 and r["priser_fundet"] >= 3
                                     else "ingen priser i teksten")
                    with open(os.path.join(UD, f"{slug}-{i}.txt"), "w", encoding="utf-8") as f:
                        f.write(url + "\n\n" + re.sub(r"\n{3,}", "\n\n", tekst)[:60000])
                except Exception as fejl:
                    r["resultat"] = "fejl: " + str(fejl).splitlines()[0][:160]
                finally:
                    page.close()
                status["sider"].append(r)
                print(slug, r.get("http"), r["resultat"], r.get("priser_fundet"), flush=True)
                time.sleep(2)
        browser.close()
    with open(os.path.join(UD, "status.json"), "w", encoding="utf-8") as f:
        json.dump(status, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    sys.exit(main())
