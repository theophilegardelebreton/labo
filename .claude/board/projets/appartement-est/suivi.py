"""Suivi quotidien des prix des annonces Bien'ici (appartements 3 chambres et plus, 800 k€ max).
Usage : python3 suivi.py   (depuis ce dossier). Met à jour historique.json et rapport.md."""
import json, subprocess, urllib.parse, datetime, os, re
DIR = os.path.dirname(os.path.abspath(__file__))
HIST = os.path.join(DIR, "historique.json")
ZONES = {"Le Perreux-sur-Marne": "-108312", "Fontenay-sous-Bois": "-109366", "Vincennes": "-108346",
         "Nogent-sur-Marne": "-109361", "Montreuil": "-129423", "Saint-Maur-des-Fossés": "-50964"}
BAS_MONTREUIL_LON = 2.435
BORD_DE_MARNE = re.compile(r"(?:proximité immédiate|quelques pas|deux pas|2 pas|face|pieds dans l.eau|\b[12] ?min(?:utes)?)[^.]{0,15}(?:des |aux |de la )?(?:bords? de (?:la )?marne|berges|quais?)|quai d.argonne|quai de l.artois|vue (?:sur la )?marne")
QUAI = re.compile(r"\bquai (?:d'|de |du |des |[a-z])")  # adresse sur un quai
FONTENAY_QUARTIERS = {"Centre-ville", "Proche Bois de Vincennes - Rer A", "Rigollots", "Parapluies"}  # Fontenay-Village au sens de Théophile

def get(url):
    out = subprocess.run(["curl", "-s", "-m", "30", "-A", "Mozilla/5.0", url], capture_output=True, text=True).stdout
    return json.loads(out)

def collect():
    ads = {}
    for ville, zone in ZONES.items():
        start = 0
        while True:
            f = {"size": 100, "from": start, "filterType": "buy", "propertyType": ["flat"], "maxPrice": 800000,
                 "minRooms": 3, "onTheMarket": [True], "zoneIdsByTypes": {"zoneIds": [zone]}}
            d = get("https://www.bienici.com/realEstateAds.json?filters=" + urllib.parse.quote(json.dumps(f, separators=(",", ":"))))
            page = d.get("realEstateAds", [])
            for a in page:
                if (a.get("bedroomsQuantity") or 0) < 3 or (a.get("surfaceArea") or 0) < 80 or isinstance(a.get("price"), list):
                    continue
                lon = ((a.get("blurInfo") or {}).get("position") or {}).get("lon")
                if ville == "Montreuil" and (lon is None or lon >= BAS_MONTREUIL_LON):
                    continue
                quartier = (a.get("district") or {}).get("libelle")
                if ville == "Fontenay-sous-Bois" and quartier not in FONTENAY_QUARTIERS:
                    continue
                if ville == "Saint-Maur-des-Fossés" and quartier != "Vieux-Saint-Maur":  # Saint-Maur Village
                    continue
                if ville == "Nogent-sur-Marne" and quartier == "Le Port sous La Lune":  # bord de Marne
                    continue
                texte = ((a.get("title") or "") + " " + (a.get("description") or "")).lower()
                if QUAI.search(texte) or (ville in ("Le Perreux-sur-Marne", "Nogent-sur-Marne") and BORD_DE_MARNE.search(texte)):
                    continue
                if ville == "Le Perreux-sur-Marne" and quartier == "Joncs Marins":
                    continue
                ads[a["id"]] = {"ville": ville, "quartier": quartier, "prix": a["price"], "surface": a.get("surfaceArea"),
                                "chambres": a.get("bedroomsQuantity"), "ascenseur": a.get("hasElevator"),
                                "url": "https://www.bienici.com/annonce/" + a["id"]}
            start += len(page)
            if not page or start >= d.get("total", 0):
                break
    return ads

def main():
    today = datetime.date.today().isoformat()
    hist = json.load(open(HIST)) if os.path.exists(HIST) else {}
    ads = collect()
    if not ads:
        raise SystemExit("Aucune annonce reçue : Bien'ici a peut-être changé ou bloqué l'accès. Historique inchangé.")
    nouvelles, baisses, hausses, retirees = [], [], [], []
    for i, a in ads.items():
        h = hist.get(i)
        if h is None:
            hist[i] = {**a, "premiere_vue": today, "derniere_vue": today, "prix_historique": [[today, a["prix"]]], "retiree": None}
            nouvelles.append(i)
            continue
        last = h["prix_historique"][-1][1]
        if a["prix"] != last:
            h["prix_historique"].append([today, a["prix"]])
            (baisses if a["prix"] < last else hausses).append((i, last, a["prix"]))
        h.update({k: v for k, v in a.items()}, derniere_vue=today, retiree=None)
    for i, h in hist.items():
        if i not in ads and h.get("retiree") is None:
            h["retiree"] = today
            retirees.append(i)
    json.dump(hist, open(HIST, "w"), ensure_ascii=False, indent=1)
    def line(i, avant=None, apres=None):
        h = hist[i]
        prix = f"{avant:,} € → {apres:,} € ({(apres / avant - 1) * 100:+.1f} %)".replace(",", " ") if avant else f"{h['prix']:,} €".replace(",", " ")
        return f"- {h['ville']}, {h['surface']} m², {h['chambres']} ch. : {prix}, en suivi depuis le {h['premiere_vue']} ([annonce]({h['url']}))"
    actives = [h for h in hist.values() if h.get("retiree") is None]
    toutes_baisses = [(i, h) for i, h in hist.items() if h.get("retiree") is None and len(h["prix_historique"]) > 1 and h["prix"] < h["prix_historique"][0][1]]
    rapport = [f"# Suivi des prix du {today}", "",
               f"{len(actives)} annonces actives, {len(nouvelles)} nouvelles, {len(baisses)} baisses, {len(hausses)} hausses et {len(retirees)} retirées aujourd'hui.", ""]
    for titre, items in (("Baisses du jour", [line(i, a, b) for i, a, b in baisses]), ("Hausses du jour", [line(i, a, b) for i, a, b in hausses]),
                         ("Nouvelles annonces", [line(i) for i in nouvelles]), ("Retirées (vendues ou suspendues)", [line(i) for i in retirees]),
                         ("Toutes les baisses depuis le début du suivi", [line(i, h["prix_historique"][0][1], h["prix"]) for i, h in toutes_baisses])):
        if items:
            rapport += [f"## {titre}", ""] + items + [""]
    open(os.path.join(DIR, "rapport.md"), "w").write("\n".join(rapport))
    print(rapport[2])

if __name__ == "__main__":
    main()
